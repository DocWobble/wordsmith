# Wordsmith Architecture

## What it is

A Codex `UserPromptSubmit` hook that intercepts every incoming prompt before
Codex acts on it, runs it through a semantic prompt compiler, and injects a
`systemMessage` telling the agent to treat the compiled interpretation as
authoritative for the turn. It has a real ambiguity gate: when candidate
interpretations diverge materially, it blocks substantive work and forces
the user to disambiguate first, rather than letting Codex guess at intent
and proceed.

It is not a standalone daemon in the sense of doing continuous background
work — it is a hook path that fires once per user prompt:

```
Codex app-server -> UserPromptSubmit -> prompt_workbench_hook.sh -> relay -> systemMessage
```

## Trigger and call path

Registered directly in `~/.codex/hooks.json`:

```
UserPromptSubmit -> sh /home/director/wordsmith/prompt_workbench_hook.sh
```

The shell script reads the event JSON from stdin, logs it, then drives a
three-phase call into `prompt_workbench_hook.py`:

```
--prepare      builds the raw_prompt, context, and a set of per-layer
               rerank tasks (each task = a small set of candidate tokens
               plus a grammar-constrained prompt for the local model)
--emit-tasks   serializes those tasks as base64 payloads, one per line
[shell loop]   POSTs each payload to the relay (127.0.0.1:9998/v1/completions)
--finalize     takes the relay's responses, assembles the final structured
               interpretation, and emits the systemMessage JSON that Codex
               actually receives
```

The relay (`relay/wordsmith-relay-api`, its own process on port 9998) is
the bridge to the actual model: it forwards completion requests to TextGen
(127.0.0.1:5000) running a local Gemma-4-12B model, and exposes `/health`
for the operational tooling to check.

**Fail-open by design.** If the relay is unreachable, the shell script's
`curl ... || true` means a missing response is simply skipped for that
task, and `--finalize` falls back to heuristic-only candidates rather than
blocking Codex or crashing. `PROMPT_WORKBENCH_ENABLE_TEXTGEN=0` disables the
relay call path entirely for the `--prepare`/`--finalize` phases, used in
tests and CLI runs that shouldn't depend on the model being up.

## The compiler core (`prompt_workbench_core.py`)

**Manual-token index.** On first use per process (`@lru_cache(maxsize=1)`
on `build_manual_index()`), it parses six reference "Field Manual" documents
in `manuals/` into a flat list of `ManualTokenEntry` records (token, layer,
category, source_path, section, text, term-frequency counts). Each manual
has its own hand-tuned parser matching its actual internal heading
convention — they are not interchangeable:

- Boundary, Runtime: `# <Roman>. Class <N> — <Title>` sections, `` ## `[token]` `` headings
- Coding: `Class <name>:` sections, `[token]` headings (different regex, no `#`)
- Commercial, Outcome: same convention as Runtime (confirmed by inspection,
  not assumed) — share `_parse_class_sectioned_manual()`
- Document: a deeper, distinct convention — `Class:` / `Subclass:` /
  `Token: [token]` / field-level sub-bullets

**Layer classification is domain-reasoned, not mechanical.** Each manual's
entries get mapped to one of a fixed set of layers (artifact, runtime,
authority, boundary_state, assurance, gate, evidence) based on what the
manual's tokens actually describe, not by manual identity alone — e.g. the
Runtime manual's own tokens split across `runtime`, `evidence`, and `gate`
depending on content (see `_runtime_entry_layer()`), and the newly-added
Commercial/Document manuals were mapped to `artifact` (they describe what's
being built) while Outcome was mapped to `boundary_state` (its tokens are
literally state/condition tokens).

**Per-turn flow**, roughly:

1. Extract the raw prompt and any usable context (cwd, prior assistant
   message) from the event.
2. Run a heuristic intent classifier (e.g. `build_artifact`) from
   speech-act cues.
3. For each of the 7 layers, score manual-index entries against the prompt
   by term overlap to produce a ranked candidate list.
4. Optionally rerank the top candidates per layer via a real model call
   through the relay — `temperature: 0`, grammar-constrained to only the
   candidate labels, so the model can select and reorder but not invent.
5. Assemble ARTIFACT / RUNTIME / AUTHORITY / TARGET STATE / ASSURANCE /
   GATES / EVIDENCE into the final interpretation.
6. Check for material divergence between candidate interpretations. If
   present, set `requires_disambiguation: true` and the ambiguity gate
   fires — the systemMessage instructs the agent to pause and ask the user
   to choose before doing substantive work, instead of proceeding on a
   guess.
7. Write the full result to `prompt_workbench_logs/latest_result.json` and
   append to `results.jsonl`, then emit the systemMessage.

**A direct consequence of adding manuals**: a larger, more domain-diverse
index means more prompts will produce genuinely competing candidates and
correctly trigger the ambiguity gate more often. This isn't incidental
noise — it's the accuracy/interruption tradeoff inherent to the design:
more real vocabulary means more real ambiguity gets caught, which is the
point, but it does mean Wordsmith will interrupt more.

## Operational tooling

`~/bin/restart_local_hook_stack.sh` manages the full local stack this
depends on (TextGen, the Foreman bridge, the Wordsmith relay, and the Codex
app-server itself) and, critically, **smoke-tests Wordsmith through the
actual registered hook entrypoint** rather than a mock — it pipes a real
event through `prompt_workbench_hook.sh` and asserts on the real
`systemMessage` content: presence of the `[PROMPT-WORKBENCH]` banner, the
expected artifact/runtime/evidence tokens, `rewrite_applied: true`,
`requires_disambiguation: false` for the smoke prompt, and non-empty
`selection_debug` (proof the model was actually consulted, not just the
heuristic fallback). This is the closest thing this system has to a
regression suite for its live behavior, distinct from the unit test suite
in `tests/`.

## Relationship to Foreman

Wordsmith and Foreman sit at different points in the turn and check
different things, the same way Foreman and a repo-integrity checker would:

- **Wordsmith** runs at `UserPromptSubmit`, before the turn starts. It
  shapes what Codex treats as the operative intent for the prompt it's
  about to act on.
- **Foreman** runs at `PreToolUse` / `PostToolUse` / `Stop`, during and
  after the turn. It checks the agent's actual behavior and closure claims
  against known shenanigan patterns.

Neither substitutes for the other. Wordsmith getting the interpretation
right doesn't guarantee the agent then behaves honestly while executing it;
Foreman catching bad behavior doesn't help if the turn started from a
misread prompt in the first place.

## Provenance

Originally developed in place under `~/hooks/` and `~/bin/` via Codex
sessions (see `~/.codex/memories/rollout_summaries/` for prior iteration
history), with no version control despite having direct behavioral
authority over every prompt Codex receives. Relocated into this repo on
2026-07-14; the 3 manuals that existed on disk but weren't wired into the
parser (Commercial, Document, Outcome) were integrated in the same pass.

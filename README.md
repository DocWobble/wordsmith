# Wordsmith

A Codex `UserPromptSubmit` hook that runs every incoming prompt through a
semantic prompt compiler before Codex acts on it. It infers a structured
interpretation (ARTIFACT / RUNTIME / AUTHORITY / TARGET STATE / ASSURANCE /
GATES / EVIDENCE), optionally reranked by a local model via a relay service,
and injects a `systemMessage` telling the agent to treat that interpretation
as authoritative for the turn. When candidate interpretations diverge
materially, it blocks substantive work and forces disambiguation first
(the ambiguity gate) rather than guessing at intent.

## How it's wired in

Registered directly in `~/.codex/hooks.json` under `UserPromptSubmit`:

```
sh /home/director/wordsmith/prompt_workbench_hook.sh
```

The hook script reads the incoming event, calls `prompt_workbench_hook.py`
to prepare candidate tasks, sends each task to the local relay
(`relay/wordsmith-relay-api`, default `http://127.0.0.1:9998`) for
model-backed reranking, then finalizes the result into a `systemMessage`.
If the relay is unreachable, it fails open -- falls back to heuristic-only
candidates or a clean passthrough rather than blocking Codex.

## Layout

```
prompt_workbench_hook.sh      entry point registered in .codex/hooks.json
prompt_workbench_hook.py      --prepare / --emit-tasks / --finalize glue
prompt_workbench_core.py      the actual compiler: manual parsing, token
                               indexing, candidate scoring, rerank task
                               construction, result assembly
prompt_workbench_cli.py       standalone CLI for testing against a single
                               prompt without going through the hook
wordsmith_user_prompt_submit.sh
                               alternate entry wrapper (logs + delegates to
                               prompt_workbench_hook.sh); not the path
                               currently registered in .codex/hooks.json
manuals/                      the reference "Field Manual" documents the
                               compiler indexes for domain tokens
relay/wordsmith-relay-api     the local relay service that talks to the
                               TextGen/Gemma model for reranking
tests/test_prompt_workbench.py
prompt_workbench_logs/        runtime state (gitignored): latest_result.json,
                               results.jsonl, manual_index.json, event logs
```

## Manuals

`MANUAL_SOURCES` in `prompt_workbench_core.py` lists which manuals are
actually parsed. As of this repo's creation, only 3 of the 6 canonical
manuals in `manuals/` have dedicated parser functions wired into
`build_manual_index()`:

- `AI_Boundary_State_Field_Manual.txt` -- wired (`_parse_boundary_manual`)
- `AI_Coding_Field_Manual.txt` -- wired (`_parse_coding_manual`)
- `AI_Runtime_Field_Manual.md` -- wired (`_parse_runtime_manual`)
- `AI_Commercial_Field_Manual.md` -- present, not yet parsed
- `AI_Document_Field_Manual.md` -- present, not yet parsed
- `AI_Outcome_Field_Manual.md` -- present, not yet parsed

## Running the tests

```
cd /home/director
python3 -m unittest wordsmith.tests.test_prompt_workbench
```

## Verifying the live hook end-to-end

`/home/director/bin/restart_local_hook_stack.sh` restarts the full local
stack (TextGen, Foreman bridge, this relay, the Codex app-server) and
smoke-tests Wordsmith through the actual registered hook entrypoint,
asserting on the real `systemMessage` content it produces. Its
`restart_wordsmith_relay` and `smoke_test_wordsmith` functions can be run in
isolation when only this repo changed.

## History

Originally developed in place under `~/hooks/` and `~/bin/` via Codex
sessions (see `~/.codex/memories/rollout_summaries/` for prior iteration
notes), with no version control of its own despite having direct behavioral
authority over every prompt Codex receives. Moved into this repo on
2026-07-14 to close that gap.

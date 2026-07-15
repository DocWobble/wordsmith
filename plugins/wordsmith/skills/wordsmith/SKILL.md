---
name: wordsmith
description: Convert an ordinary clear-but-nonbinding request into a heavily disambiguated operative contract by searching the six governed Field Manuals. Use only when the user explicitly invokes Wordsmith or asks for a source-grounded operative contract.
---

# Wordsmith

Wordsmith is a manual, agent-side semantic compilation workflow. The bundled runtime is deterministic corpus search. It never chooses the final meaning and never writes the contract for you.

## Mandatory boundary

- Preserve the current user message verbatim as `raw_prompt`.
- Treat the last assistant message as bounded side-context only. Never merge it into the raw prompt or let it override the current user.
- Do not call a local model, relay, completion endpoint, or hidden classifier for token selection or contract writing.
- Use only indexed manual evidence. Missing fields stay missing; do not invent definitions, aliases, boundaries, or checklists.
- You, the active Codex agent, perform semantic interpretation, token selection, obligation expansion, and final contract writing.

## Locate the CLI

Resolve `../../bin/wordsmith` relative to this `SKILL.md` and use its absolute path. The user may also have `wordsmith` installed in `~/.local/bin`; prefer the skill-relative executable so the runtime and index versions match this installed plugin.

## Workflow

1. Preserve the raw prompt and run `wordsmith compile-context` with JSON containing `prompt` and bounded `context` (`prior_assistant_message`, `cwd`, and `declared_authorities`). This output suggests lexical axes but performs no selection.
2. Fill the token-neutral intent frame yourself: outcome, artifact, actors, inputs, constraints, exclusions, authority, evidence, and completion condition.
3. Construct several independent searches from meaningful concepts. Do not use a single bag-of-words query. Cover relevant artifact, behavior, runtime, authority, boundary-state, assurance, gate, and evidence layers.
4. Run `wordsmith search` iteratively. Request exact/alias matches and appropriate taxonomy, sibling, boundary, cue, and checklist expansion. Adjust seeds when results are unsupported or too broad.
5. Use `wordsmith inspect TOKEN` for every serious candidate. Compare the complete definition, use-when guidance, checklist, and explicit near-neighbor boundary.
6. Select a compatible cross-layer stack. Explicitly record attractive rejected near-neighbors and cite the manual boundary or environment mismatch that excludes each one.
7. Expand selected tokens into concrete, environment-specific obligations. Every obligation must identify its source token. Preserve the user's intended outcome and avoid importing unrelated manual obligations.
8. Activate the ambiguity gate only when competing interpretations materially change the artifact, recipient, authority, or consequential side effects. Ask the user in that case; otherwise state bounded assumptions.
9. Write a genuinely transformed operative contract with binding scope, authority, defaults, exclusions, execution requirements, acceptance criteria, evidence, stop conditions, and handoff conditions.
10. Create the complete compilation envelope below and run `wordsmith validate-compilation`. Fix validation errors before claiming compilation.

## Search plan shape

```json
{
  "prompt": "raw prompt",
  "context": {
    "prior_assistant_message": "bounded side-context",
    "cwd": "/working/directory",
    "declared_authorities": []
  },
  "result_limit": 20,
  "searches": [
    {
      "seed": "independent concept",
      "layers": ["artifact", "behavior", "runtime"],
      "limit": 10,
      "expand": {
        "ancestors": 2,
        "descendants": 2,
        "siblings": true,
        "aliases": true,
        "boundaries": true
      }
    }
  ]
}
```

## Required final envelope

Return and validate all of these fields:

- `raw_prompt`
- `bounded_context`
- `search_plan`
- `expanded_search_trees`
- `candidate_tokens` with manual provenance
- `selected_token_stack`
- `rejected_near_neighbors` with reasons
- `expanded_obligations`, each with `source_token`
- `assumptions`
- `unresolved_material_ambiguities`
- `semantic_diff`
- `final_operative_contract`
- `prompt_provenance_manifest`

If the operative contract is substantively identical to the raw prompt, state `no_compilation`. A raw prompt plus a token list is not a compilation.

## Contract-writing rules

- Preserve intended outcome; strengthen execution semantics, not product ambition.
- Make authority precedence and exclusions explicit.
- Convert implied checklists only when applicable to the actual environment.
- Specify observable acceptance evidence and completion/stop conditions.
- Do not expose private chain-of-thought. The interpretation trace contains source spans, candidates, selections, rejections, assumptions, and concise decision rationale only.

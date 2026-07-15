# Wordsmith Architecture

Wordsmith separates deterministic evidence retrieval from semantic compilation.

```text
manual invocation
  -> compile-context (raw prompt + bounded side-context)
  -> deterministic multi-tree corpus search
  -> agent comparison and token-stack selection
  -> agent obligation expansion and operative-contract writing
  -> deterministic compilation-envelope validation
```

## Authority boundary

The six bundled Field Manuals are the only authority for token vocabulary, definitions, taxonomy, checklists, levers, use-when guidance, and boundaries. The generated index preserves source evidence and missing-field status; it does not complete missing manual content.

The Python runtime performs parsing, indexing, lexical matching, graph traversal, provenance emission, and structural validation. It does not infer the user's intended artifact, select the final token stack, expand obligations, or write the operative contract. Those semantic decisions belong to the active Codex agent following the Wordsmith skill.

## Runtime pattern

The skill realizes the manuals' composition pattern:

```text
[entrypoint]
+ [context-assembler]
+ [intent-resolver]
+ [ontology-mapper]
+ [token-stack-resolver]
+ [obligation-expander]
+ [confidence-gate]
+ [ambiguity-gate]
+ [semantic-prompt-compiler]
+ [interpretation-trace]
+ [prompt-provenance-manifest]
```

The CLI implements the deterministic support surfaces for that workflow:

- `compile-context` preserves input and proposes token-neutral lexical axes.
- `search` expands independent search trees through indexed evidence and taxonomy relations.
- `inspect` exposes complete source-backed token records and boundaries.
- `validate-compilation` rejects incomplete envelopes and false rewrite claims.
- `index build/check/stats` governs corpus reproducibility.

## Corpus governance

Each manual has a content hash and declared version metadata. A missing declared version remains `null`; its SHA-256 is the reproducible content identity. Each token evidence record includes its manual-qualified ID, semantic layer, taxonomy path, manual fields, field-presence map, source lines, and excerpt.

The committed JSON index is derived data. `wordsmith index check` rebuilds it in memory and fails if the tracked artifact is stale.

## Plugin and hook boundary

The repository is a Codex marketplace whose plugin lives at `plugins/wordsmith`. Installation discovers the manual skill but does not register a hook. Optional `UserPromptSubmit` support is stored outside Codex's auto-discovered hook path and requires an explicit `manage_hook.py enable` action. Even when enabled, the hook only prepares bounded context and directs the active agent to the manual skill; it performs no semantic selection.

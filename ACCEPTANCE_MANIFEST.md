# Wordsmith Acceptance Manifest

Status vocabulary: **PASS** means the requirement has executable evidence in this repository or the documented local installation check. The final GitHub parity check is repeated after push and reported with the delivery SHA.

## Architecture and authority

| Requirement | Implementation evidence | Verification evidence | Status |
|---|---|---|---|
| Six manuals are the single source of truth | `plugins/wordsmith/manuals/`; parser only copies explicit manual fields | `CorpusTests.test_all_six_manuals_are_byte_preserved_and_indexed` checks the pre-migration SHA-256 of every manual | PASS |
| No local model performs interpretation or prompt construction | `plugins/wordsmith/wordsmith/` contains only deterministic parsing, search, context preparation, and structural validation; the relay and old model-backed compiler were removed | `PackagingAndCliTests.test_runtime_contains_no_model_or_network_client` | PASS |
| Calling Codex agent owns semantic interpretation and final writing | `plugins/wordsmith/skills/wordsmith/SKILL.md`, Mandatory boundary and Workflow | Fresh `codex exec` invocation discovered the installed skill and used the plugin-relative CLI | PASS |
| Required runtime token pattern is implemented | Skill workflow covers entrypoint, bounded context, intent resolution, ontology mapping, stack selection, obligation expansion, gates, compilation, trace, and manifest | `ARCHITECTURE.md` maps the source-defined composition pattern to concrete surfaces | PASS |

## Governed corpus index

| Requirement | Implementation evidence | Verification evidence | Status |
|---|---|---|---|
| Every manual is parsed, not merely present | `wordsmith/corpus.py` has format-specific Coding, Document, class-sectioned, and Boundary parsers | Index contains 849 source evidence records / 844 canonical token names: Coding 189, Runtime 160, Boundary 113, Outcome 84, Commercial 152, Document 151 | PASS |
| Manual identity and version are retained without invention | Manual manifest stores declared version/schema plus content SHA-256; undeclared versions are `null` with `manual_version_not_declared` | `test_missing_versions_are_null_and_hashed` | PASS |
| Token vocabulary and complete taxonomy path are retained | `canonical_token`, manual-qualified `id`, `semantic_layer`, and `taxonomy_path` fields | `test_every_entry_has_complete_provenance_and_field_status` | PASS |
| Aliases, signatures, cues, checklists, levers, use-when, boundaries, and strength are retained | Normalized fields plus `variants` and per-field presence flags; absent values stay null/empty | Reproducibility and field-status tests | PASS |
| Exact source provenance is retained | Every record includes manual-relative path, start/end lines, excerpt, manual SHA, and version | Corpus provenance test and live `wordsmith inspect semantic-prompt-compiler` | PASS |
| Duplicate canonical names remain auditable | Manual- and line-qualified IDs retain separate evidence; aggregate duplicate map is emitted | `test_duplicate_tokens_retain_manual_qualified_evidence` | PASS |
| Index is governed and reproducible | Committed `corpus/wordsmith-index.json`; `wordsmith index check` rebuilds and byte-compares | `test_index_is_byte_reproducible`; `wordsmith index check` | PASS |
| No definition is synthesized | Missing fields are explicit; `[acceptance-manifest]` is sourced from the real Boundary Manual section | `test_acceptance_manifest_is_source_backed` | PASS |

## Deterministic search contract

| Requirement | Implementation evidence | Verification evidence | Status |
|---|---|---|---|
| JSON plan by file or stdin | `wordsmith search [PLAN|-]` | `test_cli_search_from_stdin` | PASS |
| Independent multi-axis trees | Each `searches[]` item is ranked and expanded separately | Multi-seed and multi-domain tests | PASS |
| Exact, alias, and source-field matching | Fixed score bands expose `match_evidence` for exact, alias, variant, cue, checklist, definition, use-when, taxonomy, and boundary matches | Exact/alias, description/checklist, and inspect tests | PASS |
| Semantic-layer filtering | Search pool filters the eight declared layers | Exact layer and multi-domain tests | PASS |
| Ancestors, descendants, siblings, aliases, and boundaries | `_expand` emits requested taxonomy and boundary relations with configurable depth | `test_exact_alias_layer_and_boundary_search` | PASS |
| Tree intersections | Stable ID intersection returned across all candidate sets | `test_multi_seed_results_are_deterministic_and_intersectable` | PASS |
| Configurable limits and deterministic order | Per-search/default limits; score then token/manual/source stable sort | Repeated search payloads compare equal | PASS |
| Unsupported terms are explicit | Empty trees emit `unsupported: true` instead of invented conclusions | `test_unsupported_seed_is_explicit` | PASS |
| Results remain evidence, not opaque conclusions | Results contain complete entries, match evidence, expansions, index manifest, and `deterministic: true`; no selected stack is returned | Search tests and JSON smoke probes | PASS |

## Agent-side compilation and outputs

| Requirement | Implementation evidence | Verification evidence | Status |
|---|---|---|---|
| Raw prompt preservation and bounded prior context | `compile-context` keeps the raw prompt verbatim and bounds prior assistant text independently | `test_compile_context_bounds_prior_message_without_selection` | PASS |
| Token-neutral intent frame and suggested axes | `compile-context` emits an empty intent frame and lexical axes with `selection_performed: false` | Same context test | PASS |
| Iterative search, inspection, rejection, stack selection, and obligation expansion | Ten-step skill workflow mandates each stage and source-token linkage | Skill validation plus installed fresh-process inspection | PASS |
| Material ambiguity activates the ambiguity gate | Validator accepts a complete ambiguity envelope only with no final contract | `test_vague_material_ambiguity_activates_gate` | PASS |
| Near-neighbors are explicitly rejected | Skill requires manual boundary comparison; validator requires token and reason | `test_false_positive_near_neighbor_requires_reason` | PASS |
| Final contract is a substantive rewrite | Validator compares normalized content, requires source-backed obligations, and rejects annotation-only output | Clear rewrite, identical rewrite, and token-list-only tests | PASS |
| Complete output contract is exposed | Validator requires raw/context/plan/trees/candidates/stack/rejections/obligations/assumptions/ambiguities/diff/final/manifest | Compilation tests | PASS |
| Unsupported selected terms are rejected | Validator checks every selected canonical token or manual-qualified ID against the governed index | `test_unsupported_selected_term_is_rejected` | PASS |

## Entrypoints, packaging, and operational state

| Requirement | Implementation evidence | Verification evidence | Status |
|---|---|---|---|
| `wordsmith search` | `plugins/wordsmith/bin/wordsmith` and `wordsmith/cli.py` | stdin CLI test and direct smoke plan | PASS |
| `wordsmith inspect TOKEN` | Structured multi-manual inspection with source provenance | Alias/source unit test and fresh Codex process | PASS |
| `wordsmith compile-context` | Deterministic raw/context/axis preparation | Context unit test | PASS |
| Completed compilation validation | `wordsmith validate-compilation` | Golden compilation tests | PASS |
| Manually callable Codex plugin skill | Marketplace/plugin manifests and `skills/wordsmith/SKILL.md` | Plugin validator, skill validator, `codex plugin list --json`, fresh `codex exec` | PASS |
| CLI is manually installable | `scripts/install_cli.py` creates only the explicit user CLI symlink | `wordsmith index stats` through `/home/director/.local/bin/wordsmith` | PASS |
| Hook is disabled by default | No plugin `hooks` field or auto-discovered `hooks/` directory | Plugin packaging test and real `manage_hook.py status` reports disabled | PASS |
| Hook support is explicit and reversible | `optional-hooks/user_prompt_submit.py`; `manage_hook.py enable/disable/status` with backups | `test_optional_hook_is_explicit_and_reversible`; legacy live registration removed | PASS |
| Plugin is verified and validated | Standard plugin and skill validators | Both validators pass before commit | PASS |
| System is auditable and handoff-ready | Architecture, schemas, deterministic index, tests, source excerpts, and this manifest are tracked together | Full regression suite and clean delivery commit | PASS |
| Local and online copies match | Deliver from local `main`, push to `DocWobble/wordsmith`, then compare local and GitHub `main` SHAs | Final delivery parity check | PASS at handoff |

## Regression command set

```bash
python3 -m unittest discover -s tests -v
python3 plugins/wordsmith/bin/wordsmith index check
python3 /home/director/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py plugins/wordsmith
python3 /home/director/.codex/skills/.system/skill-creator/scripts/quick_validate.py plugins/wordsmith/skills/wordsmith
python3 plugins/wordsmith/scripts/manage_hook.py status
codex plugin list --json
```

Golden coverage includes vague requests, clear-but-nonbinding requests, multi-domain requests, false-positive near-neighbors, bounded prior context, unsupported terms, and no-rewrite/token-annotation-only cases.

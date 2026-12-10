# Wordsmith

**Release status:** public source preview of the deterministic plugin and CLI. Search the governed manuals, compile an operative contract and validate the result locally. The runtime does not make model calls.

Wordsmith is a deterministic Codex plugin for searching six governed AI Field Manuals and helping the active Codex agent compile ordinary requests into explicit operative contracts.

The runtime never delegates semantic interpretation, token selection, obligation expansion, or final contract writing to a local language model. Those decisions remain with the active Codex agent and are made through the manually invoked Wordsmith skill.

## Repository layout

- `.agents/plugins/marketplace.json` — installable Wordsmith marketplace
- `plugins/wordsmith/` — Codex plugin, skill, CLI, manuals, governed index, and optional hook tooling
- `tests/` — deterministic corpus, search, compilation, CLI, and packaging tests
- `ACCEPTANCE_MANIFEST.md` — requirement-to-evidence map

## CLI

```bash
wordsmith search plan.json
wordsmith search < plan.json
wordsmith inspect semantic-prompt-compiler
wordsmith compile-context < context.json
wordsmith validate-compilation compilation.json
wordsmith index check
```

Install the CLI explicitly:

```bash
python3 plugins/wordsmith/scripts/install_cli.py install
```

## Plugin installation

```bash
codex plugin marketplace add "$PWD"
codex plugin add wordsmith@wordsmith
```

Plugin installation does not enable `UserPromptSubmit`. Optional hook management is always explicit:

```bash
python3 plugins/wordsmith/scripts/manage_hook.py status
python3 plugins/wordsmith/scripts/manage_hook.py enable
python3 plugins/wordsmith/scripts/manage_hook.py disable
```

## Verification

Run these from the repository root. The optional Codex plugin-creator validator is host-provided, not bundled with this repository.

```bash
python3 -m unittest discover -s tests -v
python3 plugins/wordsmith/bin/wordsmith index check
```

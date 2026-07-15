from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "wordsmith"
sys.path.insert(0, str(PLUGIN))

from wordsmith.compiler import compile_context, validate_compilation
from wordsmith.corpus import INDEX_PATH, MANUAL_DIR, build_index, canonical_json, load_index
from wordsmith.search import inspect_token, search


EXPECTED_HASHES = {
    "AI_Coding_Field_Manual.txt": "743a464499455df43e0929c669b019b1dee482db4e2f11228a6ef3bd4f5e8ba5",
    "AI_Runtime_Field_Manual.md": "08607613f45b2ec5e9bd12adf4c9b77a556be75d4a178633f693ba11f3c63ba2",
    "AI_Boundary_State_Field_Manual.txt": "c5ff09d569038319fcebe922ab7e4a61deadf33dc6c842598df9bd953b176a1b",
    "AI_Outcome_Field_Manual.md": "40ad655872136b8e7d4901dfc188ad635d654eb51e4093219400ebe0ce78b8a5",
    "AI_Commercial_Field_Manual.md": "efc0337ea6e698c6ebbda6a01f7ec944c092ac1d7240e5e939fc4b92fc17835c",
    "AI_Document_Field_Manual.md": "d06d0b7eb9ec4ca63f351f8955d40349eb18e6a5d5e73c9e472122d58f065bec",
}
EXPECTED_COUNTS = {
    "coding": 189,
    "runtime": 160,
    "boundary-state": 113,
    "outcome": 84,
    "commercial": 152,
    "document": 151,
}


class CorpusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.index = load_index()

    def test_all_six_manuals_are_byte_preserved_and_indexed(self) -> None:
        self.assertEqual(set(EXPECTED_HASHES), {path.name for path in MANUAL_DIR.iterdir() if path.is_file()})
        for filename, expected in EXPECTED_HASHES.items():
            self.assertEqual(hashlib.sha256((MANUAL_DIR / filename).read_bytes()).hexdigest(), expected)
        self.assertEqual({m["manual_id"]: m["token_entry_count"] for m in self.index["manuals"]}, EXPECTED_COUNTS)
        self.assertEqual(self.index["entry_count"], 849)
        self.assertEqual(self.index["unique_canonical_token_count"], 844)

    def test_missing_versions_are_null_and_hashed(self) -> None:
        manuals = {item["manual_id"]: item for item in self.index["manuals"]}
        self.assertEqual(manuals["commercial"]["declared_version"], "1.0")
        self.assertEqual(manuals["outcome"]["declared_version"], "1.0")
        for manual_id in ("coding", "runtime", "boundary-state", "document"):
            self.assertIsNone(manuals[manual_id]["declared_version"])
            self.assertIn("manual_version_not_declared", manuals[manual_id]["diagnostics"])
            self.assertEqual(len(manuals[manual_id]["sha256"]), 64)

    def test_every_entry_has_complete_provenance_and_field_status(self) -> None:
        for entry in self.index["entries"]:
            self.assertTrue(entry["canonical_token"])
            self.assertTrue(entry["taxonomy_path"])
            self.assertIn(entry["semantic_layer"], {"artifact", "behavior", "runtime", "authority", "boundary_state", "assurance", "gate", "evidence"})
            self.assertLessEqual(entry["source"]["line_start"], entry["source"]["line_end"])
            self.assertTrue(entry["source"]["excerpt"])
            self.assertLess(len(entry["source"]["excerpt"]), 10000, entry["id"])
            self.assertEqual(set(entry["field_presence"]), {"aliases", "definition_or_signature", "description_cues", "implicit_checklist", "decision_levers", "use_when", "boundary", "checklist_strength"})

    def test_index_is_byte_reproducible(self) -> None:
        self.assertEqual(INDEX_PATH.read_text(encoding="utf-8"), canonical_json(build_index()))

    def test_duplicate_tokens_retain_manual_qualified_evidence(self) -> None:
        duplicate = self.index["duplicate_canonical_tokens"]["decision-criteria"]
        self.assertEqual(len(duplicate), 2)
        self.assertTrue(any(value.startswith("commercial:") for value in duplicate))
        self.assertTrue(any(value.startswith("document:") for value in duplicate))

    def test_acceptance_manifest_is_source_backed(self) -> None:
        result = inspect_token("acceptance-manifest", self.index)
        self.assertTrue(result["found"])
        self.assertEqual(result["entries"][0]["semantic_layer"], "evidence")
        self.assertEqual(result["entries"][0]["source"]["line_start"], 1132)
        self.assertIn("Acceptance Manifest", result["entries"][0]["source"]["excerpt"])
        self.assertIn("concise table", result["entries"][0]["definition_or_signature"])


class SearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.index = load_index()

    def test_exact_alias_layer_and_boundary_search(self) -> None:
        plan = {
            "prompt": "Compile this prompt with a material ambiguity stop.",
            "searches": [
                {"seed": "ambiguity-gate", "layers": ["gate"], "expand": {"ancestors": 2, "siblings": True, "boundaries": True}}
            ],
        }
        result = search(plan, self.index)
        top = result["expanded_search_trees"][0]["candidates"][0]
        self.assertEqual(top["entry"]["canonical_token"], "ambiguity-gate")
        self.assertIn("exact", top["match_evidence"])
        self.assertIn("ancestors", top["expansion"])
        self.assertIn("boundary_contrasts", top["expansion"])

    def test_multi_seed_results_are_deterministic_and_intersectable(self) -> None:
        plan = {
            "prompt": "Need prompt compilation with provenance.",
            "result_limit": 12,
            "searches": [
                {"seed": "semantic prompt compiler", "layers": ["runtime", "evidence"], "expand": {"ancestors": 2, "descendants": 2, "siblings": True, "aliases": True, "boundaries": True}},
                {"seed": "prompt provenance", "layers": ["runtime", "evidence"], "expand": {"ancestors": 2, "descendants": 2, "siblings": True, "aliases": True, "boundaries": True}},
            ],
        }
        first = search(plan, self.index)
        second = search(plan, self.index)
        self.assertEqual(first, second)
        self.assertEqual(len(first["expanded_search_trees"]), 2)
        self.assertIsInstance(first["intersections"], list)

    def test_multi_domain_search_keeps_independent_trees(self) -> None:
        plan = {
            "prompt": "Build a document-backed commercial approval workflow with audit evidence.",
            "searches": [
                {"seed": "approval workflow", "layers": ["runtime", "gate"]},
                {"seed": "commercial offer", "layers": ["behavior"]},
                {"seed": "decision memorandum", "layers": ["artifact"]},
                {"seed": "audit evidence", "layers": ["assurance", "evidence"]},
            ],
        }
        result = search(plan, self.index)
        self.assertEqual([tree["seed"] for tree in result["expanded_search_trees"]], [item["seed"] for item in plan["searches"]])
        self.assertTrue(all(tree["candidate_count"] > 0 for tree in result["expanded_search_trees"]))

    def test_description_and_checklist_matches_are_exposed(self) -> None:
        result = search({"prompt": "", "searches": [{"seed": "raw prompt transformations versions", "layers": ["evidence"]}]}, self.index)
        matches = [evidence for candidate in result["expanded_search_trees"][0]["candidates"] for evidence in candidate["match_evidence"]]
        self.assertTrue(any(item.startswith(("checklist:", "description_cue:", "definition:")) for item in matches))

    def test_unsupported_seed_is_explicit(self) -> None:
        result = search({"prompt": "", "searches": [{"seed": "qzxqzxqzx"}]}, self.index)
        self.assertTrue(result["expanded_search_trees"][0]["unsupported"])

    def test_inspect_alias_and_source(self) -> None:
        result = inspect_token("split-test", self.index)
        self.assertTrue(result["found"])
        self.assertEqual(result["entries"][0]["canonical_token"], "a-b-test")
        self.assertIn("line_start", result["entries"][0]["source"])


class CompilationTests(unittest.TestCase):
    def test_compile_context_bounds_prior_message_without_selection(self) -> None:
        result = compile_context({
            "prompt": "Build a safe release process.",
            "context": {"prior_assistant_message": "x" * 5000, "cwd": "/tmp/project", "declared_authorities": ["spec.md"]},
        })
        self.assertEqual(result["raw_prompt"], "Build a safe release process.")
        self.assertEqual(len(result["bounded_context"]["prior_assistant_message"]), 4000)
        self.assertFalse(result["selection_performed"])
        self.assertFalse(result["contract_written"])

    def _valid_compilation(self) -> dict:
        return {
            "raw_prompt": "Make this release safe.",
            "bounded_context": {"prior_assistant_message": "", "cwd": "/tmp", "declared_authorities": []},
            "search_plan": {"prompt": "Make this release safe.", "searches": [{"seed": "production ready"}]},
            "expanded_search_trees": [],
            "candidate_tokens": [{"token": "production-ready", "manual": "boundary-state"}],
            "selected_token_stack": {"boundary_state": ["production-ready"], "evidence": ["acceptance-manifest"]},
            "rejected_near_neighbors": [{"token": "deployment-ready", "reason": "Release acceptance is broader than deployability."}],
            "expanded_obligations": [
                {"source_token": "production-ready", "obligation": "Pass the production acceptance checks."},
                {"source_token": "acceptance-manifest", "obligation": "Map each obligation to evidence and status."},
            ],
            "assumptions": ["The existing deployment target remains authoritative."],
            "unresolved_material_ambiguities": [],
            "semantic_diff": {"added": ["acceptance evidence", "stop condition"]},
            "final_operative_contract": "Prepare the existing release for production acceptance. Preserve the deployment target. Execute all applicable readiness checks, record evidence for every obligation, stop on unresolved critical failure, and return an acceptance manifest before declaring completion.",
            "prompt_provenance_manifest": {"index_schema_version": "1.0", "raw_prompt_hash": "example"},
            "compilation_claimed": True,
        }

    def test_clear_nonbinding_prompt_compiles_to_distinct_contract(self) -> None:
        result = validate_compilation(self._valid_compilation())
        self.assertTrue(result["valid"])
        self.assertEqual(result["status"], "compiled")
        self.assertLess(result["semantic_diff_metrics"]["similarity_ratio"], 0.8)

    def test_no_rewrite_case_reports_no_compilation(self) -> None:
        payload = self._valid_compilation()
        payload["final_operative_contract"] = payload["raw_prompt"]
        result = validate_compilation(payload)
        self.assertFalse(result["valid"])
        self.assertEqual(result["status"], "no_compilation")
        self.assertTrue(any("no compilation occurred" in error for error in result["errors"]))

    def test_token_list_appended_to_raw_prompt_is_not_compilation(self) -> None:
        payload = self._valid_compilation()
        payload["final_operative_contract"] = payload["raw_prompt"] + "\n\nARTIFACT: [production-ready]\nEVIDENCE: [acceptance-manifest]"
        result = validate_compilation(payload)
        self.assertFalse(result["valid"])
        self.assertEqual(result["status"], "no_compilation")

    def test_vague_material_ambiguity_activates_gate(self) -> None:
        payload = self._valid_compilation()
        payload["raw_prompt"] = "Build the customer thing."
        payload["final_operative_contract"] = ""
        payload["selected_token_stack"] = {}
        payload["expanded_obligations"] = []
        payload["unresolved_material_ambiguities"] = [
            {"question": "Is this onboarding or intake?", "material_effect": "It changes the artifact and recipient."}
        ]
        result = validate_compilation(payload)
        self.assertTrue(result["valid"])
        self.assertEqual(result["status"], "ambiguity_gate")

    def test_false_positive_near_neighbor_requires_reason(self) -> None:
        payload = self._valid_compilation()
        payload["rejected_near_neighbors"] = [{"token": "deployment-ready"}]
        result = validate_compilation(payload)
        self.assertFalse(result["valid"])
        self.assertTrue(any("requires token and reason" in error for error in result["errors"]))

    def test_unsupported_selected_term_is_rejected(self) -> None:
        payload = self._valid_compilation()
        payload["selected_token_stack"]["artifact"] = ["invented-token"]
        result = validate_compilation(payload)
        self.assertFalse(result["valid"])
        self.assertTrue(any("not indexed" in error for error in result["errors"]))


class PackagingAndCliTests(unittest.TestCase):
    def test_plugin_manifest_has_skill_and_no_auto_hook(self) -> None:
        manifest = json.loads((PLUGIN / ".codex-plugin" / "plugin.json").read_text())
        self.assertEqual(manifest["name"], "wordsmith")
        self.assertEqual(manifest["skills"], "./skills/")
        self.assertNotIn("hooks", manifest)
        self.assertFalse((PLUGIN / "hooks").exists())

    def test_runtime_contains_no_model_or_network_client(self) -> None:
        runtime = "\n".join(path.read_text() for path in (PLUGIN / "wordsmith").glob("*.py"))
        for forbidden in ("textgen", "gemma", "urllib.request", "v1/completions", "localhost", "127.0.0.1"):
            self.assertNotIn(forbidden, runtime.lower())

    def test_cli_search_from_stdin(self) -> None:
        plan = json.dumps({"prompt": "", "searches": [{"seed": "semantic-prompt-compiler", "layers": ["runtime"]}]})
        completed = subprocess.run(
            [sys.executable, str(PLUGIN / "bin" / "wordsmith"), "--compact", "search", "-"],
            input=plan, text=True, capture_output=True, check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        payload = json.loads(completed.stdout)
        self.assertEqual(payload["expanded_search_trees"][0]["candidates"][0]["entry"]["canonical_token"], "semantic-prompt-compiler")

    def test_optional_hook_is_explicit_and_reversible(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            hooks = home / ".codex" / "hooks.json"
            hooks.parent.mkdir(parents=True)
            hooks.write_text(json.dumps({"hooks": {"UserPromptSubmit": [{"hooks": [{"type": "command", "command": "sh /home/director/wordsmith/prompt_workbench_hook.sh"}]}]}}))
            env = {**os.environ, "HOME": temp}
            script = PLUGIN / "scripts" / "manage_hook.py"
            disabled = subprocess.run([sys.executable, str(script), "disable"], env=env, text=True, capture_output=True)
            self.assertEqual(disabled.returncode, 0, disabled.stderr)
            self.assertNotIn("UserPromptSubmit", json.loads(hooks.read_text())["hooks"])
            enabled = subprocess.run([sys.executable, str(script), "enable"], env=env, text=True, capture_output=True)
            self.assertEqual(enabled.returncode, 0, enabled.stderr)
            self.assertIn("UserPromptSubmit", json.loads(hooks.read_text())["hooks"])
            subprocess.run([sys.executable, str(script), "disable"], env=env, check=True, capture_output=True)
            self.assertNotIn("UserPromptSubmit", json.loads(hooks.read_text())["hooks"])


if __name__ == "__main__":
    unittest.main()

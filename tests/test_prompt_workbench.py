from __future__ import annotations

import json
import os
import unittest

from wordsmith.prompt_workbench_core import (
    extract_last_assistant_message_from_event,
    extract_prompt_from_event,
    parse_textgen_rerank_task_response,
    run_prompt_workbench,
)


class PromptWorkbenchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls._old_textgen = os.environ.get("PROMPT_WORKBENCH_ENABLE_TEXTGEN")
        os.environ["PROMPT_WORKBENCH_ENABLE_TEXTGEN"] = "0"

    @classmethod
    def tearDownClass(cls) -> None:
        if cls._old_textgen is None:
            os.environ.pop("PROMPT_WORKBENCH_ENABLE_TEXTGEN", None)
        else:
            os.environ["PROMPT_WORKBENCH_ENABLE_TEXTGEN"] = cls._old_textgen

    def test_go_live_lifts_to_production_ready(self) -> None:
        result = run_prompt_workbench("Make this site ready to go live.")
        self.assertIn("homepage", result.selected_tokens["artifact"])
        self.assertIn("production-ready", result.selected_tokens["boundary_state"])
        self.assertIn("acceptance-manifest", result.selected_tokens["evidence"])
        self.assertFalse(result.requires_disambiguation)

    def test_exact_source_lifts_to_contract_authority(self) -> None:
        result = run_prompt_workbench("Use this screenshot exactly. It is the source of truth.")
        self.assertTrue(
            "contract" in result.selected_tokens["authority"]
            or "canonical-reference" in result.selected_tokens["authority"]
        )
        self.assertFalse(result.requires_disambiguation)

    def test_form_for_onboarding_requires_disambiguation(self) -> None:
        result = run_prompt_workbench("Build a form for onboarding new customers.")
        self.assertTrue(result.requires_disambiguation)
        artifact_options = {item.artifact for item in result.candidate_interpretations}
        self.assertTrue({"wizard", "onboarding-flow", "intake-flow"} & artifact_options)

    def test_prompt_workbench_prompt_resolves_cleanly(self) -> None:
        prompt = (
            "Build a prompt-workbench for inline prompt enhancement and debugging of token-lifted "
            "interpretation before main agent execution. Treat the two field manuals as the "
            "canonical-reference and single-source-of-truth. Deliver it agent-safe, tool-use-safe, "
            "traceable, eval-ready, and prompt-regression-tested."
        )
        result = run_prompt_workbench(prompt)
        self.assertEqual(result.selected_tokens["artifact"], ["prompt-workbench"])
        self.assertIn("semantic-prompt-compiler", result.selected_tokens["runtime"])
        self.assertIn("canonical-reference", result.selected_tokens["authority"])
        self.assertIn("single-source-of-truth", result.selected_tokens["authority"])
        self.assertIn("agent-safe", result.selected_tokens["assurance"])
        self.assertIn("prompt-regression-tested", result.selected_tokens["assurance"])
        self.assertIn("prompt-provenance-manifest", result.selected_tokens["evidence"])
        self.assertFalse(result.requires_disambiguation)

    def test_manual_index_can_infer_unruled_artifact_token(self) -> None:
        result = run_prompt_workbench("We need a system to collect formal confirmations from responsible parties.")
        artifact_tokens = {item.token for item in result.artifact_candidates[:5]}
        self.assertIn("attestation-portal", artifact_tokens)

    def test_signoff_prompt_can_infer_approval_gate(self) -> None:
        result = run_prompt_workbench("We need a place where responsible parties can formally sign off before launch.")
        gate_tokens = {item.token for item in result.gate_candidates[:5]}
        self.assertIn("approval-gate", gate_tokens)

    def test_meta_prompt_does_not_rewrite_or_lift(self) -> None:
        result = run_prompt_workbench("What did it actually do with the prompt?")
        self.assertEqual(result.intent.mode, "meta_inspect")
        self.assertFalse(result.rewrite_applied)
        self.assertEqual(result.selected_tokens["artifact"], [])
        self.assertEqual(result.selected_tokens["boundary_state"], [])
        self.assertEqual(result.operative_prompt, "What did it actually do with the prompt?")

    def test_parse_textgen_rerank_task_response_from_api_json(self) -> None:
        task = {
            "task_id": "artifact",
            "layer": "artifact",
            "max_select": 1,
            "labels": ["A", "B", "C"],
            "label_to_token": {"A": "wizard", "B": "onboarding-flow", "C": "intake-flow"},
            "candidate_tokens": ["wizard", "onboarding-flow", "intake-flow"],
        }
        response_json = json.dumps({"choices": [{"text": "C"}]})
        parsed = parse_textgen_rerank_task_response(task, response_json)
        self.assertEqual(
            parsed,
            (
                "artifact",
                ["intake-flow"],
                "artifact: guide rerank selected [intake-flow] from [wizard], [onboarding-flow], [intake-flow]",
            ),
        )

    def test_extract_last_assistant_message_from_event(self) -> None:
        event = {
            "messages": [
                {"role": "user", "content": "first"},
                {"role": "assistant", "content": "previous assistant reply"},
                {"role": "user", "content": "current prompt"},
            ]
        }
        self.assertEqual(extract_last_assistant_message_from_event(event), "previous assistant reply")

    def test_extract_prompt_from_event_prefers_latest_user_message(self) -> None:
        event = {
            "messages": [
                {"role": "assistant", "content": "previous assistant reply"},
                {"role": "user", "content": "actual current prompt"},
            ]
        }
        self.assertEqual(extract_prompt_from_event(event), "actual current prompt")

    def test_last_assistant_context_is_retained(self) -> None:
        result = run_prompt_workbench(
            "Make the prompt enhancer use the previous assistant reply too.",
            context={"last_assistant_message": "The prior response discussed guide-grounded inference."},
        )
        self.assertIn("last_assistant_message", result.context)
        self.assertTrue(result.context["last_assistant_message"].startswith("The prior response"))


if __name__ == "__main__":
    unittest.main()

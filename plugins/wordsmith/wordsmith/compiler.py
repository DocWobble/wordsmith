from __future__ import annotations

import difflib
import re
from typing import Any

from .corpus import load_index
from .search import STOPWORDS, terms


def _bounded(value: Any, limit: int = 4000) -> str:
    text = str(value or "").strip()
    return text[-limit:]


def compile_context(payload: dict[str, Any]) -> dict[str, Any]:
    raw_prompt = _bounded(payload.get("prompt") or payload.get("raw_prompt"), 20000)
    context = payload.get("context") or {}
    bounded_context = {
        "prior_assistant_message": _bounded(context.get("prior_assistant_message") or context.get("last_assistant_message")),
        "cwd": _bounded(context.get("cwd"), 1000),
        "declared_authorities": list(context.get("declared_authorities") or []),
    }
    prompt_terms = sorted(terms(raw_prompt))
    bigrams = []
    words = [word.lower() for word in re.findall(r"[A-Za-z0-9.+#\-]+", raw_prompt)]
    for left, right in zip(words, words[1:]):
        if left not in STOPWORDS and right not in STOPWORDS and len(left) > 2 and len(right) > 2:
            phrase = f"{left} {right}"
            if phrase not in bigrams:
                bigrams.append(phrase)
    axes = (bigrams[:8] + [term for term in prompt_terms if term not in " ".join(bigrams)])[:12]
    return {
        "schema_version": "1.0",
        "raw_prompt": raw_prompt,
        "bounded_context": bounded_context,
        "suggested_search_axes": axes,
        "token_neutral_intent_frame": {
            "outcome": None, "artifact": None, "actors": [], "inputs": [], "constraints": [],
            "exclusions": [], "authority": [], "evidence": [], "completion_condition": None,
        },
        "search_plan": {
            "prompt": raw_prompt,
            "context": bounded_context,
            "searches": [{"seed": axis, "expand": {"ancestors": 2, "descendants": 2, "siblings": True, "aliases": True, "boundaries": True}} for axis in axes],
        },
        "selection_performed": False,
        "contract_written": False,
    }


def validate_compilation(payload: dict[str, Any]) -> dict[str, Any]:
    index = load_index()
    errors: list[str] = []
    required = (
        "raw_prompt", "bounded_context", "search_plan", "expanded_search_trees", "candidate_tokens",
        "selected_token_stack", "rejected_near_neighbors", "expanded_obligations", "assumptions",
        "unresolved_material_ambiguities", "semantic_diff", "final_operative_contract", "prompt_provenance_manifest",
    )
    for field in required:
        if field not in payload:
            errors.append(f"missing required field: {field}")
    valid_ids = {entry["id"] for entry in index["entries"]}
    valid_tokens = {entry["canonical_token"] for entry in index["entries"]}
    selected = payload.get("selected_token_stack") or {}
    selected_values: list[str] = []
    if isinstance(selected, dict):
        for values in selected.values():
            if isinstance(values, list):
                selected_values.extend(str(value).strip("[]") for value in values)
    else:
        errors.append("selected_token_stack must be an object of layer arrays")
    for token in selected_values:
        if token not in valid_tokens and token not in valid_ids:
            errors.append(f"selected token is not indexed: {token}")
    candidates = payload.get("candidate_tokens") or []
    for position, candidate in enumerate(candidates):
        if not isinstance(candidate, dict) or not candidate.get("token") or not (candidate.get("manual") or candidate.get("manual_id") or candidate.get("source")):
            errors.append(f"candidate_tokens[{position}] requires token and manual provenance")
    rejections = payload.get("rejected_near_neighbors") or []
    for position, rejection in enumerate(rejections):
        if not isinstance(rejection, dict) or not rejection.get("token") or not rejection.get("reason"):
            errors.append(f"rejected_near_neighbors[{position}] requires token and reason")
    obligations = payload.get("expanded_obligations") or []
    if selected_values and not obligations:
        errors.append("selected tokens require source-backed expanded obligations")
    for position, obligation in enumerate(obligations):
        if not isinstance(obligation, dict) or not obligation.get("source_token"):
            errors.append(f"expanded_obligations[{position}] requires source_token")
        elif str(obligation["source_token"]).strip("[]") not in selected_values:
            errors.append(f"expanded_obligations[{position}] cites an unselected token")
    raw = str(payload.get("raw_prompt") or "").strip()
    final = str(payload.get("final_operative_contract") or "").strip()
    normalized_raw = re.sub(r"\s+", " ", raw).lower()
    normalized_final = re.sub(r"\s+", " ", final).lower()
    similarity = difflib.SequenceMatcher(None, normalized_raw, normalized_final).ratio() if raw or final else 1.0
    remainder = normalized_final[len(normalized_raw):] if normalized_final.startswith(normalized_raw) else normalized_final
    annotation_remainder = re.sub(r"\[[^]]+\]|prompt-workbench|enhancement|artifact|runtime|authority|target state|assurance|gates|evidence", " ", remainder)
    token_annotation_only = normalized_final.startswith(normalized_raw) and len(terms(annotation_remainder)) < 4
    ambiguities = payload.get("unresolved_material_ambiguities") or []
    ambiguity_gate = bool(ambiguities)
    compiled = bool(not ambiguity_gate and final and normalized_final != normalized_raw and not token_annotation_only and obligations and not errors)
    if payload.get("compilation_claimed", True) and not compiled and not ambiguity_gate:
        errors.append("no compilation occurred: operative contract is not a validated substantive rewrite")
    if ambiguity_gate and final:
        errors.append("ambiguity gate is active; final_operative_contract must remain empty until resolution")
    valid = not errors
    status = "ambiguity_gate" if valid and ambiguity_gate else ("compiled" if valid and compiled else "no_compilation")
    return {
        "schema_version": "1.0",
        "valid": valid,
        "status": status,
        "errors": errors,
        "semantic_diff_metrics": {
            "similarity_ratio": round(similarity, 6),
            "raw_characters": len(raw),
            "operative_characters": len(final),
        },
        "compilation": payload,
    }

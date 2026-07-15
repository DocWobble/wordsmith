from __future__ import annotations

import re
from collections import defaultdict
from typing import Any

from .corpus import TOKEN_RE, entry_text, load_index


WORD_RE = re.compile(r"[a-z0-9][a-z0-9.\-]+", re.I)
STOPWORDS = {"and", "the", "for", "from", "into", "with", "this", "that", "use", "when", "not", "must", "should"}


def terms(text: str) -> set[str]:
    return {term.lower() for term in WORD_RE.findall(text) if len(term) > 2 and term.lower() not in STOPWORDS}


def _score(entry: dict[str, Any], seed: str) -> tuple[int, list[str]]:
    normalized = seed.strip().lower().strip("[]")
    seed_terms = terms(normalized)
    score = 0
    matches: list[str] = []
    if normalized == entry["canonical_token"]:
        score += 1000
        matches.append("exact")
    aliases = [value.lower() for value in entry.get("aliases", [])]
    if normalized in aliases:
        score += 900
        matches.append("alias")
    variants = [value.lower().strip("[]") for value in entry.get("variants", [])]
    if normalized in variants:
        score += 800
        matches.append("variant")
    fields = (
        ("description_cue", entry.get("description_cues"), 45),
        ("checklist", entry.get("implicit_checklist"), 30),
        ("definition", entry.get("definition_or_signature"), 25),
        ("use_when", entry.get("use_when"), 25),
        ("taxonomy", " ".join(entry.get("taxonomy_path", [])), 20),
        ("boundary", entry.get("near_neighbor_boundary"), 15),
    )
    for label, value, weight in fields:
        if not value:
            continue
        overlap = seed_terms & terms(str(value))
        if overlap:
            score += weight * len(overlap)
            matches.append(f"{label}:{','.join(sorted(overlap))}")
    token_overlap = seed_terms & terms(entry["canonical_token"])
    if token_overlap:
        score += 80 * len(token_overlap)
        matches.append(f"token:{','.join(sorted(token_overlap))}")
    return score, matches


def _relations(entries: list[dict[str, Any]]) -> tuple[dict[str, list[dict[str, Any]]], dict[tuple[str, ...], list[dict[str, Any]]]]:
    by_token: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_parent: dict[tuple[str, ...], list[dict[str, Any]]] = defaultdict(list)
    for entry in entries:
        by_token[entry["canonical_token"]].append(entry)
        path = tuple(entry.get("taxonomy_path", []))
        by_parent[path[:-1]].append(entry)
    return by_token, by_parent


def _expand(candidate: dict[str, Any], entries: list[dict[str, Any]], expand: dict[str, Any]) -> dict[str, Any]:
    by_token, by_parent = _relations(entries)
    path = candidate.get("taxonomy_path", [])
    ancestor_depth = max(0, int(expand.get("ancestors", 0)))
    descendant_depth = max(0, int(expand.get("descendants", 0)))
    result: dict[str, Any] = {
        "ancestors": [path[:i] for i in range(max(1, len(path) - ancestor_depth), len(path))],
        "descendants": [],
        "siblings": [],
        "boundary_contrasts": [],
    }
    if descendant_depth:
        base = tuple(path)
        result["descendants"] = [
            entry["id"] for entry in entries
            if tuple(entry.get("taxonomy_path", []))[: len(base)] == base
            and 0 < len(entry.get("taxonomy_path", [])) - len(base) <= descendant_depth
        ]
    if expand.get("siblings") and path:
        result["siblings"] = [entry["id"] for entry in by_parent.get(tuple(path[:-1]), []) if entry["id"] != candidate["id"]]
    if expand.get("boundaries") and candidate.get("near_neighbor_boundary"):
        refs = sorted({match.lower() for match in TOKEN_RE.findall(candidate["near_neighbor_boundary"])})
        result["boundary_contrasts"] = [
            {"token": ref, "entry_ids": [entry["id"] for entry in by_token.get(ref, [])]}
            for ref in refs
        ]
    return result


def search(plan: dict[str, Any], index: dict[str, Any] | None = None) -> dict[str, Any]:
    index = index or load_index()
    searches = plan.get("searches")
    if not isinstance(searches, list) or not searches:
        raise ValueError("search plan requires a non-empty `searches` array")
    default_limit = max(1, int(plan.get("result_limit", 20)))
    trees: list[dict[str, Any]] = []
    tree_sets: list[set[str]] = []
    all_entries = index["entries"]
    for position, request in enumerate(searches):
        seed = str(request.get("seed", "")).strip()
        if not seed:
            raise ValueError(f"searches[{position}].seed must be non-empty")
        layers = set(request.get("layers") or [])
        pool = [entry for entry in all_entries if not layers or entry["semantic_layer"] in layers]
        ranked: list[tuple[int, dict[str, Any], list[str]]] = []
        for entry in pool:
            score, matched = _score(entry, seed)
            if score > 0:
                ranked.append((score, entry, matched))
        ranked.sort(key=lambda item: (-item[0], item[1]["canonical_token"], item[1]["manual_id"], item[1]["source"]["line_start"]))
        limit = max(1, int(request.get("limit", default_limit)))
        candidates = []
        for score, entry, matched in ranked[:limit]:
            candidates.append({
                "entry": entry,
                "score": score,
                "match_evidence": matched,
                "expansion": _expand(entry, pool, request.get("expand") or {}),
            })
        candidate_ids = {item["entry"]["id"] for item in candidates}
        tree_sets.append(candidate_ids)
        trees.append({
            "seed": seed,
            "layers": sorted(layers),
            "candidate_count": len(candidates),
            "unsupported": not candidates,
            "candidates": candidates,
        })
    intersections = sorted(set.intersection(*tree_sets)) if tree_sets else []
    return {
        "schema_version": "1.0",
        "raw_prompt": plan.get("prompt", ""),
        "bounded_context": plan.get("context") or {},
        "search_plan": plan,
        "expanded_search_trees": trees,
        "intersections": intersections,
        "deterministic": True,
        "index": {
            "schema_version": index["schema_version"],
            "entry_count": index["entry_count"],
            "manuals": [{key: manual[key] for key in ("manual_id", "declared_version", "sha256")} for manual in index["manuals"]],
        },
    }


def inspect_token(token: str, index: dict[str, Any] | None = None, manual_id: str | None = None) -> dict[str, Any]:
    index = index or load_index()
    normalized = token.strip().lower().strip("[]")
    entries = [
        entry for entry in index["entries"]
        if (entry["canonical_token"] == normalized or normalized in [alias.lower() for alias in entry.get("aliases", [])])
        and (manual_id is None or entry["manual_id"] == manual_id)
    ]
    entries.sort(key=lambda item: (item["manual_id"], item["source"]["line_start"]))
    return {"schema_version": "1.0", "query": token, "found": bool(entries), "entries": entries}

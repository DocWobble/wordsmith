from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable


PLUGIN_ROOT = Path(__file__).resolve().parents[1]
MANUAL_DIR = PLUGIN_ROOT / "manuals"
INDEX_PATH = PLUGIN_ROOT / "corpus" / "wordsmith-index.json"
INDEX_SCHEMA_VERSION = "1.0"


@dataclass(frozen=True)
class ManualSpec:
    manual_id: str
    name: str
    filename: str
    parser: str
    default_layer: str


MANUAL_SPECS = (
    ManualSpec("coding", "AI Coding Field Manual", "AI_Coding_Field_Manual.txt", "coding", "artifact"),
    ManualSpec("runtime", "AI Runtime Field Manual", "AI_Runtime_Field_Manual.md", "class_sectioned", "runtime"),
    ManualSpec("boundary-state", "AI Boundary State Field Manual", "AI_Boundary_State_Field_Manual.txt", "boundary", "boundary_state"),
    ManualSpec("outcome", "AI Outcome Field Manual", "AI_Outcome_Field_Manual.md", "class_sectioned", "boundary_state"),
    ManualSpec("commercial", "AI Commercial Field Manual", "AI_Commercial_Field_Manual.md", "class_sectioned", "behavior"),
    ManualSpec("document", "AI Document Field Manual", "AI_Document_Field_Manual.md", "document", "artifact"),
)


FIELD_ALIASES = {
    "taxon": "taxonomy",
    "aliases": "aliases",
    "variants": "variants",
    "definition": "definition_or_signature",
    "demo signature": "definition_or_signature",
    "isolated function": "definition_or_signature",
    "runtime signature": "definition_or_signature",
    "commercial signature": "definition_or_signature",
    "outcome signature": "definition_or_signature",
    "document signature": "definition_or_signature",
    "description cues": "description_cues",
    "implicit checklist": "implicit_checklist",
    "design levers": "decision_levers",
    "decision levers": "decision_levers",
    "use when": "use_when",
    "use_when": "use_when",
    "boundary": "boundary",
    "not this": "boundary",
    "checklist strength": "checklist_strength",
    "checklist_strength": "checklist_strength",
}

REQUIRED_FIELDS = (
    "aliases",
    "definition_or_signature",
    "description_cues",
    "implicit_checklist",
    "decision_levers",
    "use_when",
    "boundary",
    "checklist_strength",
)

BOUNDARY_LAYER_BY_CLASS = {
    "authority and fidelity operators": "authority",
    "completion and release states": "boundary_state",
    "handoff and recipient states": "boundary_state",
    "verification, validation, and assurance states": "assurance",
    "operational lifecycle states": "assurance",
    "engineering, manufacturing, and field states": "boundary_state",
    "data, research, and knowledge states": "assurance",
    "ai-system boundary states": "assurance",
    "gate and review operators": "gate",
}

RUNTIME_EVIDENCE_TAXON = "ai runtime evidence"
TOKEN_RE = re.compile(r"\[([a-z0-9][a-z0-9.\-]*)\]", re.I)
CLASS_HEADING_RE = re.compile(r"^#\s+.*Class\s+[^—-]+[—-]\s*(.+?)\s*$", re.I)
CLASS_TOKEN_RE = re.compile(r"^##\s+`\[([a-z0-9][a-z0-9.\-]*)\]`", re.I)
CODING_TOKEN_RE = re.compile(r"^\[([a-z0-9][a-z0-9.\-]*)\]\s*$", re.I)
DOCUMENT_TOKEN_RE = re.compile(r"^####\s+Token:\s*\[([a-z0-9][a-z0-9.\-]*)\]\s*$", re.I)
FIELD_BOLD_RE = re.compile(r"^\*\*([^*]+?):\*\*\s*(.*)$")
FIELD_PLAIN_RE = re.compile(r"^([A-Za-z_ ]+):\s*(.*)$")
FIELD_DOCUMENT_RE = re.compile(r"^#####\s+([a-z_ ]+)\s*$", re.I)
FIELD_USE_WHEN_RE = re.compile(r"^Use when\s+(.+)$", re.I)


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _declared_metadata(text: str) -> tuple[str | None, str | None]:
    if not text.startswith("---\n"):
        return None, None
    frontmatter = text.split("---", 2)[1]
    version_match = re.search(r"^version:\s*(.+?)\s*$", frontmatter, re.M)
    schema_match = re.search(r"^schema_version:\s*(.+?)\s*$", frontmatter, re.M)
    return (
        version_match.group(1).strip() if version_match else None,
        schema_match.group(1).strip() if schema_match else None,
    )


def _clean_value(value: str) -> str:
    return value.strip().strip("`").strip()


def _split_list(value: str) -> list[str]:
    cleaned = re.sub(r"^[\-*]\s*", "", value.strip())
    if not cleaned:
        return []
    parts = re.split(r"\s*[,;]\s*|\n\s*[-*]\s+", cleaned)
    return [part.strip().strip("`") for part in parts if part.strip()]


def _extract_fields(lines: list[str]) -> dict[str, Any]:
    captured: dict[str, list[str]] = {}
    current: str | None = None
    for line in lines:
        stripped = line.strip()
        label: str | None = None
        initial = ""
        bold = FIELD_BOLD_RE.match(stripped)
        document = FIELD_DOCUMENT_RE.match(stripped)
        plain = FIELD_PLAIN_RE.match(stripped)
        use_when = FIELD_USE_WHEN_RE.match(stripped)
        if bold:
            label, initial = bold.group(1), bold.group(2)
        elif document:
            label = document.group(1)
        elif plain and plain.group(1).strip().lower() in FIELD_ALIASES:
            label, initial = plain.group(1), plain.group(2)
        elif use_when:
            label, initial = "use when", use_when.group(1)
        if label:
            canonical = FIELD_ALIASES.get(label.strip().lower())
            if canonical:
                current = canonical
                captured.setdefault(current, [])
                if initial.strip():
                    captured[current].append(initial.strip())
            continue
        if current and stripped and not stripped.startswith("---"):
            captured[current].append(stripped)

    fields: dict[str, Any] = {}
    for key in REQUIRED_FIELDS:
        value = "\n".join(captured.get(key, [])).strip()
        fields[key] = _split_list(value) if key in {"aliases"} else (value or None)
    fields["variants"] = _split_list("\n".join(captured.get("variants", [])))
    fields["taxonomy"] = "\n".join(captured.get("taxonomy", [])).strip() or None
    return fields


def _taxonomy_path(class_name: str, subclass: str, taxon: str | None) -> list[str]:
    path: list[str] = []
    for item in (class_name, subclass):
        if item and item not in path:
            path.append(item)
    if taxon:
        for item in re.split(r"\s*[→>]\s*", taxon.splitlines()[0]):
            item = item.strip()
            if item and item not in path:
                path.append(item)
    return path


def _semantic_layer(spec: ManualSpec, class_name: str, token: str, fields: dict[str, Any]) -> str:
    if token == "acceptance-manifest":
        return "evidence"
    if spec.manual_id == "boundary-state":
        return BOUNDARY_LAYER_BY_CLASS.get(class_name.lower(), spec.default_layer)
    if spec.manual_id == "runtime":
        taxon = (fields.get("taxonomy") or "").lower()
        if RUNTIME_EVIDENCE_TAXON in taxon:
            return "evidence"
        if token.endswith("-gate") or " gate" in taxon:
            return "gate"
    return spec.default_layer


def _record(
    spec: ManualSpec,
    manifest: dict[str, Any],
    token: str,
    class_name: str,
    subclass: str,
    start_line: int,
    end_line: int,
    lines: list[str],
) -> dict[str, Any]:
    fields = _extract_fields(lines)
    source_excerpt = "\n".join(lines).strip()
    layer = _semantic_layer(spec, class_name, token, fields)
    present = {key: bool(fields.get(key)) for key in REQUIRED_FIELDS}
    return {
        "id": f"{spec.manual_id}:{token}:{start_line}",
        "canonical_token": token,
        "manual_id": spec.manual_id,
        "manual": spec.name,
        "manual_version": manifest["declared_version"],
        "manual_sha256": manifest["sha256"],
        "semantic_layer": layer,
        "taxonomy_path": _taxonomy_path(class_name, subclass, fields.get("taxonomy")),
        "aliases": fields["aliases"],
        "variants": fields["variants"],
        "definition_or_signature": fields["definition_or_signature"],
        "description_cues": fields["description_cues"],
        "implicit_checklist": fields["implicit_checklist"],
        "decision_levers": fields["decision_levers"],
        "use_when": fields["use_when"],
        "near_neighbor_boundary": fields["boundary"],
        "checklist_strength": fields["checklist_strength"],
        "field_presence": present,
        "source": {
            "path": f"manuals/{spec.filename}",
            "line_start": start_line,
            "line_end": end_line,
            "excerpt": source_excerpt,
        },
    }


def _flush_token(
    records: list[dict[str, Any]], spec: ManualSpec, manifest: dict[str, Any], token: str | None,
    class_name: str, subclass: str, start: int, end: int, buffer: list[str]
) -> None:
    if token and buffer:
        records.append(_record(spec, manifest, token, class_name, subclass, start, end, buffer))


def _parse_manual(spec: ManualSpec, manifest: dict[str, Any], text: str) -> list[dict[str, Any]]:
    lines = text.splitlines()
    records: list[dict[str, Any]] = []
    class_name = ""
    subclass = ""
    token: str | None = None
    start = 0
    buffer: list[str] = []

    for number, line in enumerate(lines, 1):
        stripped = line.strip()
        class_match = CLASS_HEADING_RE.match(stripped)
        if spec.parser == "coding" and stripped.startswith("Class "):
            _flush_token(records, spec, manifest, token, class_name, subclass, start, number - 1, buffer)
            class_name = stripped.split(":", 1)[-1].strip()
            subclass, token, buffer = "", None, []
            continue
        if spec.parser == "document" and stripped.startswith("## Class:"):
            _flush_token(records, spec, manifest, token, class_name, subclass, start, number - 1, buffer)
            class_name = stripped.split(":", 1)[-1].strip()
            subclass, token, buffer = "", None, []
            continue
        if spec.parser == "document" and stripped.startswith("### Subclass:"):
            _flush_token(records, spec, manifest, token, class_name, subclass, start, number - 1, buffer)
            subclass = stripped.split(":", 1)[-1].strip()
            token, buffer = None, []
            continue
        if class_match and spec.parser in {"class_sectioned", "boundary"}:
            _flush_token(records, spec, manifest, token, class_name, subclass, start, number - 1, buffer)
            class_name = class_match.group(1).strip()
            subclass, token, buffer = "", None, []
            continue

        match = None
        if spec.parser == "coding":
            match = CODING_TOKEN_RE.match(stripped)
            if match and not any(
                (candidate_match := FIELD_PLAIN_RE.match(candidate.strip()))
                and candidate_match.group(1).strip().lower() == "taxon"
                for candidate in lines[number : min(len(lines), number + 8)]
            ):
                match = None
        elif spec.parser == "document":
            match = DOCUMENT_TOKEN_RE.match(stripped)
        else:
            match = CLASS_TOKEN_RE.match(stripped)
        if match:
            _flush_token(records, spec, manifest, token, class_name, subclass, start, number - 1, buffer)
            token = match.group(1).lower()
            start = number
            buffer = [line]
            continue
        if token and stripped == "---" and spec.parser in {"class_sectioned", "boundary"}:
            buffer.append(line)
            _flush_token(records, spec, manifest, token, class_name, subclass, start, number, buffer)
            token, buffer = None, []
            continue
        if token:
            buffer.append(line)

    _flush_token(records, spec, manifest, token, class_name, subclass, start, len(lines), buffer)

    if spec.manual_id == "boundary-state" and not any(r["canonical_token"] == "acceptance-manifest" for r in records):
        section_start = next((i for i, line in enumerate(lines, 1) if line.startswith("# XIII. Acceptance Manifest")), None)
        if section_start:
            section_lines = lines[section_start - 1 :]
            record = _record(
                spec, manifest, "acceptance-manifest", "Acceptance Manifest", "",
                section_start, len(lines), section_lines,
            )
            definition_start = next((i for i, line in enumerate(section_lines) if line.strip() == "## Definition"), None)
            definition_end = next((i for i, line in enumerate(section_lines) if line.strip() == "## Why it matters"), None)
            if definition_start is not None:
                definition = "\n".join(section_lines[definition_start + 1 : definition_end]).strip()
                if definition:
                    record["definition_or_signature"] = definition
                    record["field_presence"]["definition_or_signature"] = True
            records.append(record)
    return records


def build_index(manual_dir: Path = MANUAL_DIR) -> dict[str, Any]:
    manifests: list[dict[str, Any]] = []
    records: list[dict[str, Any]] = []
    for spec in MANUAL_SPECS:
        path = manual_dir / spec.filename
        data = path.read_bytes()
        text = data.decode("utf-8")
        declared_version, declared_schema = _declared_metadata(text)
        manifest = {
            "manual_id": spec.manual_id,
            "name": spec.name,
            "path": f"manuals/{spec.filename}",
            "declared_version": declared_version,
            "declared_schema_version": declared_schema,
            "sha256": _sha256(data),
            "bytes": len(data),
            "parser": spec.parser,
            "diagnostics": [] if declared_version else ["manual_version_not_declared"],
        }
        manual_records = _parse_manual(spec, manifest, text)
        manifest["token_entry_count"] = len(manual_records)
        manifests.append(manifest)
        records.extend(manual_records)

    records.sort(key=lambda item: (item["canonical_token"], item["manual_id"], item["source"]["line_start"]))
    duplicate_names: dict[str, list[str]] = {}
    for record in records:
        duplicate_names.setdefault(record["canonical_token"], []).append(record["id"])
    duplicate_names = {key: value for key, value in duplicate_names.items() if len(value) > 1}
    return {
        "schema_version": INDEX_SCHEMA_VERSION,
        "manuals": manifests,
        "entry_count": len(records),
        "unique_canonical_token_count": len({record["canonical_token"] for record in records}),
        "duplicate_canonical_tokens": duplicate_names,
        "entries": records,
    }


def canonical_json(payload: dict[str, Any]) -> str:
    return json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"


def write_index(path: Path = INDEX_PATH) -> dict[str, Any]:
    payload = build_index()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(canonical_json(payload), encoding="utf-8")
    return payload


def load_index(path: Path = INDEX_PATH, verify: bool = True) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if verify:
        rebuilt = build_index()
        if canonical_json(payload) != canonical_json(rebuilt):
            raise ValueError("governed index is stale; run `wordsmith index build`")
    return payload


def entry_text(entry: dict[str, Any]) -> str:
    values: Iterable[Any] = (
        entry["canonical_token"], entry.get("aliases", []), entry.get("variants", []),
        entry.get("definition_or_signature"), entry.get("description_cues"),
        entry.get("implicit_checklist"), entry.get("decision_levers"),
        entry.get("use_when"), entry.get("near_neighbor_boundary"), entry.get("taxonomy_path", []),
    )
    parts: list[str] = []
    for value in values:
        if isinstance(value, list):
            parts.extend(str(item) for item in value)
        elif value:
            parts.append(str(value))
    return "\n".join(parts)

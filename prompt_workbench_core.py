#!/usr/bin/env python3
from __future__ import annotations

import json
import math
import os
import re
import urllib.error
import urllib.request
from collections import Counter
from dataclasses import asdict, dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Any


MANUAL_SOURCES = [
    "/home/director/wordsmith/manuals/AI_Boundary_State_Field_Manual.txt",
    "/home/director/wordsmith/manuals/AI_Coding_Field_Manual.txt",
    "/home/director/wordsmith/manuals/AI_Runtime_Field_Manual.md",
    "/home/director/wordsmith/manuals/AI_Commercial_Field_Manual.md",
    "/home/director/wordsmith/manuals/AI_Document_Field_Manual.md",
    "/home/director/wordsmith/manuals/AI_Outcome_Field_Manual.md",
]

WORKBENCH_ROOT = Path("/home/director/wordsmith")
WORKBENCH_SCOPE_ROOT = Path("/home/director")
WORKBENCH_LOG_DIR = WORKBENCH_ROOT / "prompt_workbench_logs"
LATEST_RESULT_PATH = WORKBENCH_LOG_DIR / "latest_result.json"
RESULT_LOG_PATH = WORKBENCH_LOG_DIR / "results.jsonl"
MANUAL_INDEX_PATH = WORKBENCH_LOG_DIR / "manual_index.json"
TEXTGEN_COMPLETIONS_URL = os.environ.get(
    "PROMPT_WORKBENCH_TEXTGEN_URL",
    "http://127.0.0.1:5000/v1/completions",
)
TEXTGEN_MODEL = os.environ.get("PROMPT_WORKBENCH_TEXTGEN_MODEL", "gemma-4-12B-it-q6_k_m.gguf")
GUIDE_RERANK_MAX_CANDIDATES = 6
INTENT_LABELS = (
    "meta_inspect",
    "build_artifact",
    "request_readiness",
    "bind_authority",
    "request_review",
    "mixed_ambiguous",
)
INTENT_GRAMMAR = 'root ::= "meta_inspect" | "build_artifact" | "request_readiness" | "bind_authority" | "request_review" | "mixed_ambiguous"'


def _compile(pattern: str) -> re.Pattern[str]:
    return re.compile(pattern, re.IGNORECASE)


@dataclass
class TokenCandidate:
    token: str
    confidence: float
    reason: str
    matched_phrases: list[str] = field(default_factory=list)
    source: str = "manual-derived"
    category: str | None = None


@dataclass
class InterpretationOption:
    label: str
    artifact: str
    confidence: float
    rationale: str


@dataclass
class PromptIntent:
    mode: str
    confidence: float
    source: str
    reason: str
    matched_phrases: list[str] = field(default_factory=list)


@dataclass
class PromptWorkbenchResult:
    raw_prompt: str
    context: dict[str, Any]
    intent: PromptIntent
    artifact_candidates: list[TokenCandidate]
    runtime_candidates: list[TokenCandidate]
    authority_candidates: list[TokenCandidate]
    boundary_state_candidates: list[TokenCandidate]
    assurance_candidates: list[TokenCandidate]
    gate_candidates: list[TokenCandidate]
    evidence_candidates: list[TokenCandidate]
    selected_tokens: dict[str, list[str]]
    rewrite_applied: bool
    requires_disambiguation: bool
    ambiguity_reason: str | None
    candidate_interpretations: list[InterpretationOption]
    enhanced_prompt: str
    operative_prompt: str
    debug_summary: list[str]
    selection_debug: list[str]

    def to_dict(self) -> dict[str, Any]:
        return {
            "raw_prompt": self.raw_prompt,
            "context": self.context,
            "intent": asdict(self.intent),
            "artifact_candidates": [asdict(item) for item in self.artifact_candidates],
            "runtime_candidates": [asdict(item) for item in self.runtime_candidates],
            "authority_candidates": [asdict(item) for item in self.authority_candidates],
            "boundary_state_candidates": [asdict(item) for item in self.boundary_state_candidates],
            "assurance_candidates": [asdict(item) for item in self.assurance_candidates],
            "gate_candidates": [asdict(item) for item in self.gate_candidates],
            "evidence_candidates": [asdict(item) for item in self.evidence_candidates],
            "selected_tokens": self.selected_tokens,
            "rewrite_applied": self.rewrite_applied,
            "requires_disambiguation": self.requires_disambiguation,
            "ambiguity_reason": self.ambiguity_reason,
            "candidate_interpretations": [asdict(item) for item in self.candidate_interpretations],
            "enhanced_prompt": self.enhanced_prompt,
            "operative_prompt": self.operative_prompt,
            "debug_summary": self.debug_summary,
            "selection_debug": self.selection_debug,
        }


@dataclass
class ManualTokenEntry:
    token: str
    layer: str
    category: str | None
    source_path: str
    section: str
    text: str
    terms: Counter[str]

    def to_dict(self) -> dict[str, Any]:
        return {
            "token": self.token,
            "layer": self.layer,
            "category": self.category,
            "source_path": self.source_path,
            "section": self.section,
            "text": self.text,
        }


ARTIFACT_RULES = [
    {
        "token": "prompt-workbench",
        "confidence": 0.99,
        "reason": "Prompt enhancement, rewriting, and debug inspection point to a prompt-workbench artifact.",
        "patterns": [
            _compile(r"\[prompt-workbench\]"),
            _compile(r"\bprompt[- ]workbench\b"),
            _compile(r"\binline prompt enhancement\b"),
            _compile(r"\btoken[- ]lift"),
            _compile(r"\boperative prompt\b"),
            _compile(r"\benhanced prompt\b"),
        ],
        "category": "artifact",
    },
    {
        "token": "copilot",
        "confidence": 0.84,
        "reason": "An assistant layer that improves the user's request before execution behaves like a copilot.",
        "patterns": [
            _compile(r"\bcopilot\b"),
            _compile(r"\bassistant layer\b"),
            _compile(r"\bhelp me prompt\b"),
        ],
        "category": "artifact",
    },
    {
        "token": "agent",
        "confidence": 0.78,
        "reason": "Requests about agent behavior or main agent execution indicate an agent-centric artifact.",
        "patterns": [
            _compile(r"\bmain agent execution\b"),
            _compile(r"\bagent execution\b"),
            _compile(r"\bagent\b"),
        ],
        "category": "artifact",
    },
    {
        "token": "evaluation-harness",
        "confidence": 0.8,
        "reason": "Visible debug state, tests, and prompt regression imply an evaluation harness component.",
        "patterns": [
            _compile(r"\beval[- ]ready\b"),
            _compile(r"\bprompt regression\b"),
            _compile(r"\bregression test"),
            _compile(r"\bdebug state\b"),
            _compile(r"\bacceptance manifest\b"),
        ],
        "category": "artifact",
    },
    {
        "token": "wizard",
        "confidence": 0.74,
        "reason": "A generic form with sequential onboarding or validation usually upgrades to wizard.",
        "patterns": [
            _compile(r"\bform\b"),
            _compile(r"\bstep[- ]by[- ]step\b"),
            _compile(r"\bmulti[- ]step\b"),
            _compile(r"\bonboard(?:ing)?\b"),
        ],
        "category": "form-family",
    },
    {
        "token": "onboarding-flow",
        "confidence": 0.76,
        "reason": "Onboarding language usually implies an activation-oriented onboarding flow.",
        "patterns": [
            _compile(r"\bonboard(?:ing)?\b"),
            _compile(r"\bfirst[- ]time user\b"),
            _compile(r"\bactivation\b"),
        ],
        "category": "form-family",
    },
    {
        "token": "intake-flow",
        "confidence": 0.72,
        "reason": "Structured data collection and question sequencing usually upgrades to intake-flow.",
        "patterns": [
            _compile(r"\bintake\b"),
            _compile(r"\bquestion(?:naire)?\b"),
            _compile(r"\bcollect\b.*\bdetails\b"),
            _compile(r"\bform\b"),
        ],
        "category": "form-family",
    },
    {
        "token": "survey",
        "confidence": 0.68,
        "reason": "Feedback or opinion collection usually means survey rather than a generic form.",
        "patterns": [
            _compile(r"\bsurvey\b"),
            _compile(r"\bfeedback\b"),
            _compile(r"\bresponses?\b"),
        ],
        "category": "form-family",
    },
    {
        "token": "assessment",
        "confidence": 0.69,
        "reason": "Judgment, scoring, or recommendations point to assessment rather than a basic form.",
        "patterns": [
            _compile(r"\bassessment\b"),
            _compile(r"\bscore\b"),
            _compile(r"\brecommendation\b"),
            _compile(r"\bevaluate\b"),
        ],
        "category": "form-family",
    },
    {
        "token": "landing-page",
        "confidence": 0.74,
        "reason": "Conversion-oriented site language aligns with landing-page.",
        "patterns": [
            _compile(r"\blanding page\b"),
            _compile(r"\bcampaign page\b"),
            _compile(r"\blead gen\b"),
        ],
        "category": "site-family",
    },
    {
        "token": "homepage",
        "confidence": 0.7,
        "reason": "Broad site or homepage language aligns with homepage unless a narrower page token is present.",
        "patterns": [
            _compile(r"\bhomepage\b"),
            _compile(r"\bhome page\b"),
            _compile(r"\bsite\b"),
            _compile(r"\bwebsite\b"),
        ],
        "category": "site-family",
    },
    {
        "token": "search-engine",
        "confidence": 0.71,
        "reason": "General search requests align with search-engine.",
        "patterns": [
            _compile(r"\bsearch\b"),
            _compile(r"\bfind\b"),
            _compile(r"\blook up\b"),
        ],
        "category": "search-family",
    },
    {
        "token": "semantic-search",
        "confidence": 0.86,
        "reason": "Intent-based or meaning-based retrieval aligns with semantic-search.",
        "patterns": [
            _compile(r"\bsemantic search\b"),
            _compile(r"\bby intent\b"),
            _compile(r"\bby meaning\b"),
            _compile(r"\bhigh-value token search\b"),
            _compile(r"\bsearch.*all available plugins\b"),
        ],
        "category": "search-family",
    },
]

RUNTIME_RULES = [
    {
        "token": "semantic-prompt-compiler",
        "confidence": 0.96,
        "reason": "Prompt lifting into a governed operative specification implies semantic-prompt-compiler.",
        "patterns": [
            _compile(r"\binline prompt enhancement\b"),
            _compile(r"\btoken[- ]lift(?:ed)?\b"),
            _compile(r"\boperative prompt\b"),
            _compile(r"\bgoverned executable specification\b"),
            _compile(r"\bwordsmith\b"),
        ],
    },
    {
        "token": "intent-resolver",
        "confidence": 0.9,
        "reason": "Interpreting what the user is actually asking for implies intent-resolver.",
        "patterns": [
            _compile(r"\bwhat .*actually asking\b"),
            _compile(r"\binfer relevant tokens\b"),
            _compile(r"\bconsider the prompt\b"),
            _compile(r"\bintent\b"),
        ],
    },
    {
        "token": "context-assembler",
        "confidence": 0.88,
        "reason": "Using local context and prior conversation to shape interpretation implies context-assembler.",
        "patterns": [
            _compile(r"\blocal context\b"),
            _compile(r"\blast response\b"),
            _compile(r"\bcurrent prompt\b"),
            _compile(r"\bcontext\b"),
        ],
    },
    {
        "token": "retrieval-controller",
        "confidence": 0.89,
        "reason": "Searching indexed guides and deciding what evidence to retrieve implies retrieval-controller.",
        "patterns": [
            _compile(r"\bindex(?:ed|ing)?\b"),
            _compile(r"\bretrieve\b"),
            _compile(r"\bsearch the manuals\b"),
            _compile(r"\btop[- ]k\b"),
        ],
    },
]

AUTHORITY_RULES = [
    {
        "token": "contract",
        "confidence": 0.95,
        "reason": "Exact-match or binding-source language implies contract.",
        "patterns": [
            _compile(r"\bcontract\b"),
            _compile(r"\bexactly\b"),
            _compile(r"\bmake this thing exactly\b"),
            _compile(r"\bbinding\b"),
            _compile(r"\bapproved screenshot\b"),
        ],
    },
    {
        "token": "canonical-reference",
        "confidence": 0.92,
        "reason": "Explicit reference-governs language implies canonical-reference.",
        "patterns": [
            _compile(r"\bcanonical(?: reference)?\b"),
            _compile(r"\bsource of truth\b"),
            _compile(r"\bgoverning reference\b"),
            _compile(r"\btreat .* as the canonical\b"),
        ],
    },
    {
        "token": "single-source-of-truth",
        "confidence": 0.93,
        "reason": "One winning authority source maps to single-source-of-truth.",
        "patterns": [
            _compile(r"\bsingle[- ]source[- ]of[- ]truth\b"),
            _compile(r"\bsource of truth\b"),
            _compile(r"\bone reference wins\b"),
        ],
    },
    {
        "token": "normative-specification",
        "confidence": 0.9,
        "reason": "Specs, schemas, or OpenAPI-like sources imply normative-specification.",
        "patterns": [
            _compile(r"\bnormative specification\b"),
            _compile(r"\bopenapi\b"),
            _compile(r"\bschema\b"),
            _compile(r"\bspec(?:ification)?\b"),
        ],
    },
]

BOUNDARY_STATE_RULES = [
    {
        "token": "production-ready",
        "confidence": 0.96,
        "reason": "Go-live or live deployment language maps to production-ready.",
        "patterns": [
            _compile(r"\bproduction-ready\b"),
            _compile(r"\bgo live\b"),
            _compile(r"\bgo-live\b"),
            _compile(r"\bready to go live\b"),
            _compile(r"\bready to go live\b"),
            _compile(r"\blive site\b"),
        ],
    },
    {
        "token": "deployment-ready",
        "confidence": 0.84,
        "reason": "Deployment or release pipeline language maps to deployment-ready.",
        "patterns": [
            _compile(r"\bdeploy(?:ment)?\b"),
            _compile(r"\bship\b"),
            _compile(r"\brelease\b"),
            _compile(r"\bready to deploy\b"),
        ],
    },
    {
        "token": "launch-ready",
        "confidence": 0.8,
        "reason": "Launch timing or launch preparation language maps to launch-ready.",
        "patterns": [
            _compile(r"\blaunch\b"),
            _compile(r"\bready to launch\b"),
        ],
    },
    {
        "token": "handoff-ready",
        "confidence": 0.77,
        "reason": "Requests for clean debugging and operable transfer imply handoff-ready.",
        "patterns": [
            _compile(r"\bhandoff-ready\b"),
            _compile(r"\bdebug(?:ging)? while we test\b"),
            _compile(r"\bready for others\b"),
            _compile(r"\bmaintainable\b"),
        ],
    },
    {
        "token": "audit-ready",
        "confidence": 0.75,
        "reason": "Visible rationale, logs, and proof surfaces imply audit-ready.",
        "patterns": [
            _compile(r"\baudit-ready\b"),
            _compile(r"\bwhy each token was selected\b"),
            _compile(r"\bvisible debug state\b"),
            _compile(r"\btraceable\b"),
        ],
    },
]

ASSURANCE_RULES = [
    {
        "token": "agent-safe",
        "confidence": 0.93,
        "reason": "Prompt rewriting before main agent execution implies agent-safe behavior.",
        "patterns": [
            _compile(r"\bagent-safe\b"),
            _compile(r"\bmain agent execution\b"),
            _compile(r"\bbefore main agent execution\b"),
        ],
    },
    {
        "token": "tool-use-safe",
        "confidence": 0.91,
        "reason": "Prompt enhancement that affects tool use implies tool-use-safe checks.",
        "patterns": [
            _compile(r"\btool-use-safe\b"),
            _compile(r"\btool use\b"),
            _compile(r"\bhook\b"),
        ],
    },
    {
        "token": "traceable",
        "confidence": 0.9,
        "reason": "Visible reasoning and logs imply traceable.",
        "patterns": [
            _compile(r"\btraceable\b"),
            _compile(r"\bdebug\b"),
            _compile(r"\bwhy each token was selected\b"),
            _compile(r"\blog\b"),
            _compile(r"\bpreserve\b"),
        ],
    },
    {
        "token": "eval-ready",
        "confidence": 0.89,
        "reason": "Testing token-lifted behavior implies eval-ready.",
        "patterns": [
            _compile(r"\beval-ready\b"),
            _compile(r"\btest(?:ing)?\b"),
            _compile(r"\bconfidence scoring\b"),
            _compile(r"\bacceptance\b"),
        ],
    },
    {
        "token": "prompt-regression-tested",
        "confidence": 0.88,
        "reason": "Stable prompt lifting requires prompt regression testing.",
        "patterns": [
            _compile(r"\bprompt-regression-tested\b"),
            _compile(r"\bprompt regression\b"),
            _compile(r"\btoken-lifted interpretation\b"),
            _compile(r"\binline prompt enhancement\b"),
        ],
    },
    {
        "token": "observable",
        "confidence": 0.8,
        "reason": "Debug state and logs imply observable behavior.",
        "patterns": [
            _compile(r"\bobservable\b"),
            _compile(r"\bvisible debug state\b"),
            _compile(r"\blogs?\b"),
        ],
    },
    {
        "token": "WCAG-2.2-AA-conformant",
        "confidence": 0.92,
        "reason": "Accessibility language should upgrade to the named WCAG token.",
        "patterns": [
            _compile(r"\bwcag\b"),
            _compile(r"\baccessible\b"),
            _compile(r"\baccessibility\b"),
        ],
    },
]

EVIDENCE_RULES = [
    {
        "token": "acceptance-manifest",
        "confidence": 0.96,
        "reason": "Boundary-state and inferred obligation work should emit an acceptance-manifest.",
        "patterns": [
            _compile(r"\bacceptance-manifest\b"),
            _compile(r"\bacceptance manifest\b"),
            _compile(r"\bproof\b"),
            _compile(r"\bevidence\b"),
            _compile(r"\bresidual gaps?\b"),
        ],
    },
    {
        "token": "interpretation-trace",
        "confidence": 0.94,
        "reason": "Visible token-selection rationale and prompt debugging imply interpretation-trace.",
        "patterns": [
            _compile(r"\bshow why each token was selected\b"),
            _compile(r"\bdebug how the system interpreted the prompt\b"),
            _compile(r"\btoken matches\b"),
            _compile(r"\binterpretation trace\b"),
        ],
    },
    {
        "token": "prompt-provenance-manifest",
        "confidence": 0.94,
        "reason": "Preserving raw prompt, context sources, transformations, and final operative prompt implies prompt-provenance-manifest.",
        "patterns": [
            _compile(r"\braw prompt\b"),
            _compile(r"\benhanced prompt\b"),
            _compile(r"\bfinal operative prompt\b"),
            _compile(r"\bprovenance\b"),
        ],
    },
]

GATE_RULES = [
    {
        "token": "approval-gate",
        "confidence": 0.95,
        "reason": "Formal sign-off or human approval before consequential progress implies approval-gate.",
        "patterns": [
            _compile(r"\bsign off\b"),
            _compile(r"\bapproval\b"),
            _compile(r"\bauthorized person\b"),
            _compile(r"\brequire .* approvals?\b"),
        ],
    },
    {
        "token": "ambiguity-gate",
        "confidence": 0.94,
        "reason": "Pausing to ask the user when interpretations would materially diverge implies ambiguity-gate.",
        "patterns": [
            _compile(r"\bif multiple materially different\b"),
            _compile(r"\bask the user to choose\b"),
            _compile(r"\bpause and present\b"),
            _compile(r"\bambiguit(?:y|ies)\b"),
        ],
    },
    {
        "token": "confidence-gate",
        "confidence": 0.9,
        "reason": "Auto-apply only when interpretation is unambiguous or sufficiently clear implies confidence-gate.",
        "patterns": [
            _compile(r"\bif one interpretation is unambiguous\b"),
            _compile(r"\bauto-apply only when clear\b"),
            _compile(r"\bconfidence\b"),
        ],
    },
    {
        "token": "preflight-check",
        "confidence": 0.86,
        "reason": "Checking readiness before starting work implies preflight-check.",
        "patterns": [
            _compile(r"\bbefore starting\b"),
            _compile(r"\bcheck .* before .* work\b"),
            _compile(r"\bpreflight\b"),
        ],
    },
]

EXPLICIT_TOKEN_RE = re.compile(r"\[([a-z0-9][a-z0-9\-\.]*)\]", re.IGNORECASE)
PROMPT_KEYS = (
    "prompt",
    "user_prompt",
    "userPrompt",
    "message",
    "text",
    "content",
    "input",
    "submission",
)
MANUAL_TOKEN_HEADING_RE = re.compile(r"^\[([a-z0-9][a-z0-9\-\.]*)\]\s*$", re.IGNORECASE)
MANUAL_BOUNDARY_TOKEN_HEADING_RE = re.compile(r"^##\s+`\[([a-z0-9][a-z0-9\-\.]*)\]`", re.IGNORECASE)
STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "before",
    "build",
    "by",
    "do",
    "for",
    "from",
    "get",
    "go",
    "have",
    "how",
    "i",
    "if",
    "in",
    "into",
    "is",
    "it",
    "its",
    "main",
    "make",
    "me",
    "new",
    "of",
    "on",
    "or",
    "our",
    "please",
    "raw",
    "ready",
    "show",
    "site",
    "so",
    "system",
    "that",
    "the",
    "their",
    "them",
    "there",
    "these",
    "this",
    "to",
    "up",
    "user",
    "users",
    "we",
    "what",
    "with",
    "you",
    "your",
}
WEAK_RETRIEVAL_TERMS = {
    "actual",
    "after",
    "build",
    "can",
    "do",
    "easy",
    "evidence",
    "later",
    "like",
    "inspect",
    "make",
    "need",
    "place",
    "prepare",
    "ready",
    "source",
    "should",
    "system",
    "truth",
    "use",
    "want",
    "where",
}
BOUNDARY_SECTION_TO_LAYER = {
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
CODING_CLASS_TO_CATEGORY = {
    "presentation surfaces": "presentation-surface",
    "guided flow tokens": "guided-flow",
    "discovery and retrieval tokens": "discovery-retrieval",
    "data comprehension tokens": "data-comprehension",
    "creation and manipulation tokens": "creation-manipulation",
    "intelligence and processing tokens": "intelligence-processing",
    "control and operations tokens": "control-operations",
    "collaboration and communication tokens": "collaboration-communication",
    "decision logic systems": "decision-logic",
    "evidence, audit, and governance systems": "governance-systems",
    "graph, knowledge, and semantic systems": "semantic-systems",
    "security, fraud, and risk systems": "security-fraud-and-risk-systems",
    "data quality and transformation systems": "data-quality-and-transformation-systems",
}
RUNTIME_CLASS_TO_LAYER = {
    "xiii. class x - observation, evidence, and replay": "evidence",
    "xvi. class xiii - ai runtime and semantic mediation": "runtime",
    "xvii. runtime composition patterns": "runtime",
    "xviii. runtime prompt grammar": "runtime",
    "xix. runtime execution manifest": "evidence",
    "xx. diagnostic questions": "runtime",
    "xxi. failure modes": "runtime",
    "xxii. upgrade map": "runtime",
    "xxiii. compact secondary runtime registry": "runtime",
    "xxiv. highest-leverage runtime tokens": "runtime",
    "xxv. discovery rule": "runtime",
    "xxvi. final rule": "runtime",
}
RUNTIME_EVIDENCE_TOKENS = {
    "interpretation-trace",
    "prompt-provenance-manifest",
    "provenance-trace",
    "audit-journal",
}
RUNTIME_GATE_TOKENS = {
    "approval-gate",
    "ambiguity-gate",
    "confidence-gate",
    "preflight-check",
    "admission-controller",
    "tool-policy-enforcer",
}
CATEGORY_HINTS = {
    "governance-systems": {"attest", "attestation", "approve", "approval", "audit", "compliance", "responsible", "sign", "signer", "signoff"},
    "security-fraud-and-risk-systems": {"attack", "endpoint", "exposure", "exploit", "risk", "security", "threat", "vulnerability"},
    "data-comprehension": {"analysis", "chart", "finding", "report", "section", "summary", "table"},
    "data-quality-and-transformation-systems": {"diff", "difference", "duplicate", "mismatch", "reconcile", "reconciliation", "resolve", "source"},
    "guided-flow": {"activate", "first-time", "form", "intake", "onboarding", "questionnaire", "step"},
    "site-family": {"homepage", "landing", "site", "website"},
}
INTENT_RULES = {
    "meta_inspect": [
        (_compile(r"^\s*what did\b"), 4),
        (_compile(r"^\s*why did\b"), 4),
        (_compile(r"^\s*how did\b"), 4),
        (_compile(r"^\s*does (?:it|this|that)\b"), 3),
        (_compile(r"^\s*did (?:it|you|this|that)\b"), 3),
        (_compile(r"\bseem to be firing\b"), 4),
        (_compile(r"\bfiring at all\b"), 4),
        (_compile(r"\bwhat .*do with the prompt\b"), 5),
        (_compile(r"\bexplain\b.*\bprompt\b"), 2),
        (_compile(r"\bdebug\b.*\bprompt\b"), 2),
    ],
    "build_artifact": [
        (_compile(r"^\s*(build|create|implement|make|add|fix|wire|turn)\b"), 5),
        (_compile(r"^\s*we need (?:a|an|the)\b"), 4),
        (_compile(r"\bneed a place\b"), 4),
        (_compile(r"\bneed a system\b"), 4),
        (_compile(r"\bbuild\b"), 3),
        (_compile(r"\bimplement\b"), 3),
        (_compile(r"\bcreate\b"), 3),
        (_compile(r"\bprompt-workbench\b"), 3),
        (_compile(r"\bfeature\b"), 2),
        (_compile(r"\bhook\b"), 2),
    ],
    "request_readiness": [
        (_compile(r"\bready to go live\b"), 5),
        (_compile(r"\bgo[- ]live\b"), 5),
        (_compile(r"\bproduction-ready\b"), 5),
        (_compile(r"\bready to deploy\b"), 4),
        (_compile(r"\bdeploy(?:ment)?\b"), 3),
        (_compile(r"\blaunch-ready\b"), 4),
        (_compile(r"\bhandoff-ready\b"), 4),
    ],
    "bind_authority": [
        (_compile(r"\bsource of truth\b"), 5),
        (_compile(r"\bcanonical(?: reference)?\b"), 5),
        (_compile(r"\bsingle[- ]source[- ]of[- ]truth\b"), 5),
        (_compile(r"\bcontract\b"), 4),
        (_compile(r"\bexactly\b"), 3),
        (_compile(r"\bspec(?:ification)?\b"), 3),
    ],
    "request_review": [
        (_compile(r"^\s*review\b"), 5),
        (_compile(r"^\s*audit\b"), 5),
        (_compile(r"^\s*diagnos(?:e|is)\b"), 4),
        (_compile(r"\btroubleshoot\b"), 4),
        (_compile(r"\bevaluate\b"), 3),
        (_compile(r"\binspect\b"), 3),
        (_compile(r"\bregression\b"), 3),
        (_compile(r"\bproblem\b"), 3),
        (_compile(r"\bbroken\b"), 3),
        (_compile(r"\bissue\b"), 3),
        (_compile(r"\bnot working\b"), 3),
        (_compile(r"\bfail(?:s|ed|ing)?\b"), 2),
    ],
}
INTENT_SELECTION_LIMITS = {
    "meta_inspect": {"artifact": 0, "runtime": 0, "authority": 0, "boundary_state": 0, "assurance": 0, "gate": 0, "evidence": 0},
    "build_artifact": {"artifact": 1, "runtime": 2, "authority": 2, "boundary_state": 2, "assurance": 5, "gate": 2, "evidence": 3},
    "request_readiness": {"artifact": 1, "runtime": 2, "authority": 2, "boundary_state": 2, "assurance": 5, "gate": 2, "evidence": 3},
    "bind_authority": {"artifact": 1, "runtime": 1, "authority": 3, "boundary_state": 1, "assurance": 3, "gate": 1, "evidence": 3},
    "request_review": {"artifact": 0, "runtime": 1, "authority": 1, "boundary_state": 0, "assurance": 1, "gate": 0, "evidence": 2},
    "mixed_ambiguous": {"artifact": 1, "runtime": 2, "authority": 2, "boundary_state": 2, "assurance": 5, "gate": 2, "evidence": 3},
}
INTENT_REWRITE_MODES = {"build_artifact", "request_readiness", "bind_authority", "request_review", "mixed_ambiguous"}


def ensure_log_dir() -> None:
    WORKBENCH_LOG_DIR.mkdir(parents=True, exist_ok=True)


def _textgen_enabled() -> bool:
    return os.environ.get("PROMPT_WORKBENCH_ENABLE_TEXTGEN", "1").strip().lower() not in {
        "0",
        "false",
        "no",
        "off",
    }


def _slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _normalize_terms(text: str) -> list[str]:
    normalized = re.sub(r"[^a-z0-9]+", " ", text.lower())
    terms: list[str] = []
    for raw_term in normalized.split():
        if len(raw_term) < 3 or raw_term in STOPWORDS:
            continue
        term = raw_term
        if term.endswith("ies") and len(term) > 4:
            term = term[:-3] + "y"
        elif term.endswith("s") and len(term) > 4:
            term = term[:-1]
        terms.append(term)
    return terms


def _term_counter(text: str) -> Counter[str]:
    return Counter(_normalize_terms(text))


def _category_fit_score(category: str | None, query_terms: Counter[str]) -> float:
    if not category:
        return 0.0
    hints = CATEGORY_HINTS.get(category)
    if not hints:
        return 0.0
    matched = sum(1 for term in query_terms if term in hints)
    if matched == 0:
        return -0.35
    return min(0.24, 0.08 * matched)


def _write_manual_index(entries: list[ManualTokenEntry]) -> None:
    ensure_log_dir()
    payload = {
        "manual_sources": MANUAL_SOURCES,
        "entry_count": len(entries),
        "entries": [entry.to_dict() for entry in entries],
    }
    MANUAL_INDEX_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")


def _parse_boundary_manual(path: str) -> list[ManualTokenEntry]:
    entries: list[ManualTokenEntry] = []
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    current_section = ""
    current_layer = "boundary_state"
    token: str | None = None
    buffer: list[str] = []

    def flush() -> None:
        nonlocal token, buffer
        if not token:
            return
        text = "\n".join(line.rstrip() for line in buffer).strip()
        if text:
            entries.append(
                ManualTokenEntry(
                    token=token,
                    layer=current_layer,
                    category=_slugify(current_section) if current_section else None,
                    source_path=path,
                    section=current_section,
                    text=text,
                    terms=_term_counter(text),
                )
            )
        token = None
        buffer = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("# ") and "Class" in stripped:
            flush()
            section_name = stripped.split("—", 1)[-1].strip() if "—" in stripped else stripped.lstrip("# ").strip()
            current_section = section_name
            current_layer = BOUNDARY_SECTION_TO_LAYER.get(section_name.lower(), current_layer)
            continue
        match = MANUAL_BOUNDARY_TOKEN_HEADING_RE.match(stripped)
        if match:
            flush()
            token = match.group(1)
            continue
        if token:
            buffer.append(line)

    flush()
    acceptance_text = (
        "[acceptance-manifest] companion artifact for high-level state tokens. "
        "A concise table showing obligation, source token, implementation or evidence, "
        "status, and assumption or residual gap."
    )
    entries.append(
        ManualTokenEntry(
            token="acceptance-manifest",
            layer="evidence",
            category="acceptance-manifest",
            source_path=path,
            section="Acceptance Manifest",
            text=acceptance_text,
            terms=_term_counter(acceptance_text),
        )
    )
    return entries


def _parse_coding_manual(path: str) -> list[ManualTokenEntry]:
    entries: list[ManualTokenEntry] = []
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    current_class = ""
    token: str | None = None
    buffer: list[str] = []

    def flush() -> None:
        nonlocal token, buffer
        if not token:
            return
        text = "\n".join(line.rstrip() for line in buffer).strip()
        if text:
            entries.append(
                ManualTokenEntry(
                    token=token,
                    layer="artifact",
                    category=CODING_CLASS_TO_CATEGORY.get(current_class.lower(), _slugify(current_class) if current_class else None),
                    source_path=path,
                    section=current_class,
                    text=text,
                    terms=_term_counter(text),
                )
            )
        token = None
        buffer = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("Class "):
            flush()
            current_class = stripped.split(":", 1)[-1].strip()
            continue
        match = MANUAL_TOKEN_HEADING_RE.match(stripped)
        if match:
            flush()
            token = match.group(1)
            continue
        if token:
            if stripped == "⸻":
                continue
            buffer.append(line)

    flush()
    return entries


def _runtime_entry_layer(token: str, current_class: str, text: str) -> str:
    if token in RUNTIME_EVIDENCE_TOKENS:
        return "evidence"
    if token in RUNTIME_GATE_TOKENS:
        return "gate"
    lowered_class = current_class.lower()
    if RUNTIME_CLASS_TO_LAYER.get(lowered_class) == "evidence":
        return "evidence"
    lowered_text = text.lower()
    if "taxon: ai runtime evidence" in lowered_text or "durable handoff and evidence artifact" in lowered_text:
        return "evidence"
    return "runtime"


def _parse_runtime_manual(path: str) -> list[ManualTokenEntry]:
    entries: list[ManualTokenEntry] = []
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    current_class = ""
    token: str | None = None
    buffer: list[str] = []

    def flush() -> None:
        nonlocal token, buffer
        if not token:
            return
        text = "\n".join(line.rstrip() for line in buffer).strip()
        if text:
            entries.append(
                ManualTokenEntry(
                    token=token,
                    layer=_runtime_entry_layer(token, current_class, text),
                    category=_slugify(current_class) if current_class else "runtime",
                    source_path=path,
                    section=current_class,
                    text=text,
                    terms=_term_counter(text),
                )
            )
        token = None
        buffer = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("# ") and "Class" in stripped:
            flush()
            current_class = stripped.lstrip("# ").strip()
            continue
        match = MANUAL_BOUNDARY_TOKEN_HEADING_RE.match(stripped)
        if match:
            flush()
            token = match.group(1)
            continue
        if token:
            buffer.append(line)

    flush()
    return entries


def _parse_class_sectioned_manual(path: str, *, layer: str) -> list[ManualTokenEntry]:
    """
    Shared parser for manuals using the "# <Roman>. Class <N> -- <Title>"
    section convention plus "## `[token]`" token headings -- the same
    structural convention as the Runtime manual. Commercial and Outcome
    manuals both use this convention (confirmed by heading-pattern grep
    before writing this). Category comes from the class title; layer is a
    fixed value per manual since these manuals' tokens all describe one kind
    of thing (what's being built, or what state is targeted) rather than
    mixing layers within the manual the way Runtime's own tokens do.
    """
    entries: list[ManualTokenEntry] = []
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    current_class = ""
    token: str | None = None
    buffer: list[str] = []

    def flush() -> None:
        nonlocal token, buffer
        if not token:
            return
        text = "\n".join(line.rstrip() for line in buffer).strip()
        if text:
            entries.append(
                ManualTokenEntry(
                    token=token,
                    layer=layer,
                    category=_slugify(current_class) if current_class else None,
                    source_path=path,
                    section=current_class,
                    text=text,
                    terms=_term_counter(text),
                )
            )
        token = None
        buffer = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("# ") and "Class" in stripped:
            flush()
            current_class = stripped.split("—", 1)[-1].strip() if "—" in stripped else stripped.lstrip("# ").strip()
            continue
        match = MANUAL_BOUNDARY_TOKEN_HEADING_RE.match(stripped)
        if match:
            flush()
            token = match.group(1)
            continue
        if token:
            buffer.append(line)

    flush()
    return entries


def _parse_commercial_manual(path: str) -> list[ManualTokenEntry]:
    return _parse_class_sectioned_manual(path, layer="artifact")


def _parse_outcome_manual(path: str) -> list[ManualTokenEntry]:
    return _parse_class_sectioned_manual(path, layer="boundary_state")


DOCUMENT_TOKEN_HEADING_RE = re.compile(r"^####\s+Token:\s*\[([a-z0-9][a-z0-9\-\.]*)\]\s*$", re.IGNORECASE)


def _parse_document_manual(path: str) -> list[ManualTokenEntry]:
    """
    Document manual uses a distinct, deeper heading convention than the
    other 5 manuals: "## Class: <Name>" / "### Subclass: <Name>" /
    "#### Token: [token]" / "##### <field>" sub-fields. All entries are
    document-genre or document-construction tokens -- they describe what
    kind of artifact is being produced, the same role Coding manual's
    uniform artifact-layer tokens play -- so layer is fixed to "artifact"
    here too, with category from the Class name.
    """
    entries: list[ManualTokenEntry] = []
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    current_class = ""
    token: str | None = None
    buffer: list[str] = []

    def flush() -> None:
        nonlocal token, buffer
        if not token:
            return
        text = "\n".join(line.rstrip() for line in buffer).strip()
        if text:
            entries.append(
                ManualTokenEntry(
                    token=token,
                    layer="artifact",
                    category=_slugify(current_class) if current_class else None,
                    source_path=path,
                    section=current_class,
                    text=text,
                    terms=_term_counter(text),
                )
            )
        token = None
        buffer = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("## Class:"):
            flush()
            current_class = stripped.split(":", 1)[-1].strip()
            continue
        match = DOCUMENT_TOKEN_HEADING_RE.match(stripped)
        if match:
            flush()
            token = match.group(1)
            continue
        if token:
            buffer.append(line)

    flush()
    return entries


@lru_cache(maxsize=1)
def build_manual_index() -> tuple[list[ManualTokenEntry], dict[str, int], int]:
    entries: list[ManualTokenEntry] = []
    boundary_path, coding_path, runtime_path, commercial_path, document_path, outcome_path = MANUAL_SOURCES
    entries.extend(_parse_boundary_manual(boundary_path))
    entries.extend(_parse_coding_manual(coding_path))
    entries.extend(_parse_runtime_manual(runtime_path))
    entries.extend(_parse_commercial_manual(commercial_path))
    entries.extend(_parse_document_manual(document_path))
    entries.extend(_parse_outcome_manual(outcome_path))
    document_frequency: dict[str, int] = {}
    for entry in entries:
        for term in entry.terms:
            document_frequency[term] = document_frequency.get(term, 0) + 1
    _write_manual_index(entries)
    return entries, document_frequency, len(entries)


def write_result_log(payload: dict[str, Any]) -> None:
    ensure_log_dir()
    LATEST_RESULT_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    with RESULT_LOG_PATH.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, ensure_ascii=True) + "\n")


def _collect_strings(obj: Any) -> list[str]:
    if isinstance(obj, str):
        return [obj]
    if isinstance(obj, dict):
        strings: list[str] = []
        for value in obj.values():
            strings.extend(_collect_strings(value))
        return strings
    if isinstance(obj, list):
        strings: list[str] = []
        for value in obj:
            strings.extend(_collect_strings(value))
        return strings
    return []


def _context_lines(context: dict[str, Any]) -> list[str]:
    lines: list[str] = []
    cwd = context.get("cwd")
    if isinstance(cwd, str) and cwd.strip():
        lines.append(f"cwd={cwd.strip()}")
    hook_name = context.get("hook_event_name")
    if isinstance(hook_name, str) and hook_name.strip():
        lines.append(f"hook={hook_name.strip()}")
    last_assistant = context.get("last_assistant_message")
    if isinstance(last_assistant, str) and last_assistant.strip():
        collapsed = " ".join(last_assistant.split())
        if len(collapsed) > 240:
            collapsed = collapsed[:237].rstrip() + "..."
        lines.append(f"last_assistant={collapsed}")
    return lines


def _build_inference_query(prompt: str, context: dict[str, Any]) -> str:
    lines = [prompt.strip()]
    cwd = context.get("cwd")
    if isinstance(cwd, str) and cwd.strip():
        lines.append(f"cwd={cwd.strip()}")
    hook_name = context.get("hook_event_name")
    if isinstance(hook_name, str) and hook_name.strip():
        lines.append(f"hook={hook_name.strip()}")
    return "\n".join(line for line in lines if line).strip()


def extract_prompt_from_event(event: dict[str, Any]) -> str:
    for key in PROMPT_KEYS:
        value = event.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    for key in ("messages", "conversation", "items"):
        value = event.get(key)
        if isinstance(value, list):
            for item in reversed(value):
                if not isinstance(item, dict):
                    continue
                role = item.get("role")
                if isinstance(role, str) and role.lower() == "user":
                    for field in ("content", "text", "message"):
                        field_value = item.get(field)
                        if isinstance(field_value, str) and field_value.strip():
                            return field_value.strip()
                        if isinstance(field_value, list):
                            strings = _collect_strings(field_value)
                            joined = "\n".join(part.strip() for part in strings if part.strip())
                            if joined.strip():
                                return joined.strip()
            strings = _collect_strings(value)
            joined = "\n".join(item.strip() for item in strings if item.strip())
            if joined.strip():
                return joined.strip()
    strings = _collect_strings(event)
    joined = "\n".join(item.strip() for item in strings if item.strip())
    return joined.strip()


def extract_last_assistant_message_from_event(event: dict[str, Any]) -> str:
    for key in ("messages", "conversation", "items"):
        value = event.get(key)
        if not isinstance(value, list):
            continue
        for item in reversed(value):
            if not isinstance(item, dict):
                continue
            role = item.get("role")
            if not isinstance(role, str) or role.lower() != "assistant":
                continue
            for field in ("content", "text", "message"):
                field_value = item.get(field)
                if isinstance(field_value, str) and field_value.strip():
                    return field_value.strip()
                if isinstance(field_value, list):
                    strings = _collect_strings(field_value)
                    joined = "\n".join(part.strip() for part in strings if part.strip())
                    if joined.strip():
                        return joined.strip()
    for key in ("last_assistant_message", "lastAssistantMessage", "assistant_response", "assistantResponse"):
        value = event.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return ""


def _dedupe_candidates(candidates: list[TokenCandidate]) -> list[TokenCandidate]:
    merged: dict[str, TokenCandidate] = {}
    for item in candidates:
        existing = merged.get(item.token)
        if not existing:
            merged[item.token] = item
            continue
        existing.confidence = max(existing.confidence, item.confidence)
        if item.reason not in existing.reason:
            existing.reason = f"{existing.reason} {item.reason}".strip()
        existing.matched_phrases.extend(phrase for phrase in item.matched_phrases if phrase not in existing.matched_phrases)
    return sorted(merged.values(), key=lambda item: item.confidence, reverse=True)


def _infer_intent_heuristic(prompt: str) -> PromptIntent:
    scores = {label: 0 for label in INTENT_LABELS}
    matches: dict[str, list[str]] = {label: [] for label in INTENT_LABELS}
    for label, rules in INTENT_RULES.items():
        for pattern, weight in rules:
            match = pattern.search(prompt)
            if not match:
                continue
            scores[label] += weight
            phrase = match.group(0)
            if phrase not in matches[label]:
                matches[label].append(phrase)

    ranked = sorted(INTENT_LABELS[:-1], key=lambda label: scores[label], reverse=True)
    top = ranked[0]
    second = ranked[1]
    top_score = scores[top]
    second_score = scores[second]

    if top_score == 0:
        return PromptIntent(
            mode="mixed_ambiguous",
            confidence=0.32,
            source="heuristic",
            reason="No strong speech-act cues were detected.",
        )

    if second_score >= top_score - 1 and second_score > 0:
        return PromptIntent(
            mode="mixed_ambiguous",
            confidence=0.48,
            source="heuristic",
            reason=f"Competing intent cues overlapped between {top} and {second}.",
            matched_phrases=matches[top] + matches[second],
        )

    confidence = min(0.96, 0.56 + 0.06 * top_score + 0.04 * max(top_score - second_score, 0))
    return PromptIntent(
        mode=top,
        confidence=round(confidence, 2),
        source="heuristic",
        reason=f"Heuristic speech-act cues favored {top}.",
        matched_phrases=matches[top],
    )


def _extract_intent_label(text: str) -> str | None:
    for label in INTENT_LABELS:
        if re.search(rf"\b{re.escape(label)}\b", text):
            return label
    return None


def _infer_intent_textgen(prompt: str) -> PromptIntent | None:
    if not _textgen_enabled():
        return None
    instruction = (
        "Classify the user prompt into one label.\n"
        "Labels:\n"
        "- meta_inspect: asks what happened, why, whether something fired, or to explain/debug the enhancer itself.\n"
        "- build_artifact: asks to build, implement, create, change, or fix a thing.\n"
        "- request_readiness: asks to make something ready for launch, live use, deploy, production, or handoff.\n"
        "- bind_authority: asks to follow a contract, exact reference, source of truth, or canonical specification.\n"
        "- request_review: asks for review, audit, diagnosis, or evaluation of an existing thing.\n"
        "- mixed_ambiguous: materially mixes multiple modes without a clear primary act.\n\n"
        "Examples:\n"
        "Prompt: What did it actually do with the prompt?\n"
        "Label: meta_inspect\n\n"
        "Prompt: Build a prompt-workbench for inline prompt enhancement and debugging.\n"
        "Label: build_artifact\n\n"
        "Prompt: Make this site ready to go live.\n"
        "Label: request_readiness\n\n"
        "Prompt: Use this screenshot exactly. It is the source of truth.\n"
        "Label: bind_authority\n\n"
        "Prompt: Review this auth flow for regressions.\n"
        "Label: request_review\n\n"
        "Now classify this prompt.\n"
        f"Prompt: {prompt}\n"
        "Label:"
    )
    payload = {
        "model": TEXTGEN_MODEL,
        "prompt": instruction,
        "max_tokens": 16,
        "temperature": 0,
        "enable_thinking": False,
        "reasoning_effort": "low",
        "grammar_string": INTENT_GRAMMAR,
    }
    request = urllib.request.Request(
        TEXTGEN_COMPLETIONS_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=6) as response:
            raw = response.read().decode("utf-8")
    except (OSError, urllib.error.URLError, urllib.error.HTTPError, TimeoutError):
        return None

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return None
    choices = data.get("choices")
    if not isinstance(choices, list) or not choices:
        return None
    text = choices[0].get("text", "")
    if not isinstance(text, str):
        return None
    label = _extract_intent_label(text.strip())
    if not label:
        return None
    return PromptIntent(
        mode=label,
        confidence=0.82,
        source="textgen",
        reason="Local Gemma classifier inferred the primary speech act from the raw prompt.",
        matched_phrases=[],
    )


def _infer_prompt_intent(prompt: str) -> PromptIntent:
    heuristic = _infer_intent_heuristic(prompt)
    should_query_textgen = not EXPLICIT_TOKEN_RE.search(prompt)
    textgen = _infer_intent_textgen(prompt) if should_query_textgen else None
    if not textgen:
        return heuristic
    if heuristic.mode == textgen.mode:
        return PromptIntent(
            mode=textgen.mode,
            confidence=max(heuristic.confidence, 0.91),
            source="heuristic+textgen",
            reason=f"{heuristic.reason} Local Gemma agreed.",
            matched_phrases=heuristic.matched_phrases,
        )
    if heuristic.mode == "build_artifact" and heuristic.confidence >= 0.85 and prompt.strip().lower().startswith(
        ("build", "create", "implement", "make", "add", "fix", "wire", "turn")
    ):
        return PromptIntent(
            mode=heuristic.mode,
            confidence=heuristic.confidence,
            source="heuristic>textgen",
            reason=f"{heuristic.reason} The imperative build phrasing outweighed a conflicting textgen label of {textgen.mode}.",
            matched_phrases=heuristic.matched_phrases,
        )
    if heuristic.mode == "mixed_ambiguous" or heuristic.confidence < 0.8:
        return PromptIntent(
            mode=textgen.mode,
            confidence=textgen.confidence,
            source="textgen",
            reason=textgen.reason,
        )
    return PromptIntent(
        mode=textgen.mode,
        confidence=textgen.confidence,
        source="heuristic+textgen",
        reason=f"{textgen.reason} It overrode the heuristic label of {heuristic.mode}.",
    )


def _find_explicit_tokens(prompt: str, valid_tokens: set[str], category: str | None = None) -> list[TokenCandidate]:
    candidates: list[TokenCandidate] = []
    for match in EXPLICIT_TOKEN_RE.finditer(prompt):
        token = match.group(1)
        if token in valid_tokens:
            candidates.append(
                TokenCandidate(
                    token=token,
                    confidence=1.0,
                    reason=f"The prompt explicitly invoked [{token}].",
                    matched_phrases=[match.group(0)],
                    source="prompt-explicit",
                    category=category,
                )
            )
    return candidates


def _match_rules(prompt: str, rules: list[dict[str, Any]]) -> list[TokenCandidate]:
    candidates: list[TokenCandidate] = []
    for rule in rules:
        phrases: list[str] = []
        for pattern in rule["patterns"]:
            match = pattern.search(prompt)
            if match:
                phrases.append(match.group(0))
        if phrases:
            candidates.append(
                TokenCandidate(
                    token=rule["token"],
                    confidence=rule["confidence"],
                    reason=rule["reason"],
                    matched_phrases=phrases,
                    category=rule.get("category"),
                )
            )
    return candidates


def _retrieve_manual_matches(
    query_text: str,
    layer: str,
    valid_tokens: set[str] | None = None,
    limit: int = 8,
) -> list[tuple[float, ManualTokenEntry, list[str]]]:
    query_terms = _term_counter(query_text)
    if not query_terms:
        return []
    entries, document_frequency, doc_count = build_manual_index()
    scored: list[tuple[float, ManualTokenEntry, list[str]]] = []
    for entry in entries:
        if entry.layer != layer:
            continue
        if valid_tokens is not None and entry.token not in valid_tokens:
            continue
        overlap = [term for term in query_terms if term in entry.terms]
        if not overlap:
            continue
        nonweak_overlap = [term for term in overlap if term not in WEAK_RETRIEVAL_TERMS]
        if not nonweak_overlap:
            continue
        if layer == "artifact" and len(nonweak_overlap) < 2:
            continue
        if layer in {"runtime", "gate"} and len(nonweak_overlap) < 2:
            continue
        score = 0.0
        for term in nonweak_overlap:
            tf = entry.terms[term]
            idf = math.log((doc_count + 1) / (document_frequency.get(term, 0) + 1)) + 1.0
            score += (1.0 + math.log(tf)) * idf
        normalization = math.sqrt(sum(entry.terms.values()) or 1)
        score /= normalization
        if layer == "artifact":
            if max((len(term) for term in nonweak_overlap), default=0) <= 5:
                score *= 0.72
            score *= 1.0 + _category_fit_score(entry.category, query_terms)
            if score <= 0:
                continue
        scored.append((score, entry, nonweak_overlap))

    if not scored:
        return []
    scored.sort(key=lambda item: item[0], reverse=True)
    return scored[:limit]


def _manual_index_candidates(query_text: str, layer: str, valid_tokens: set[str] | None = None) -> list[TokenCandidate]:
    scored = _retrieve_manual_matches(query_text, layer, valid_tokens=valid_tokens, limit=8)
    if not scored:
        return []
    top_score = scored[0][0] or 1.0
    candidates: list[TokenCandidate] = []
    for score, entry, overlap in scored:
        relative = score / top_score if top_score else 0.0
        confidence = round(0.45 + 0.4 * relative, 2)
        candidates.append(
            TokenCandidate(
                token=entry.token,
                confidence=confidence,
                reason=(
                    f"Manual index matched {', '.join(overlap[:4])} against the "
                    f"{entry.section or entry.layer} entry for [{entry.token}]."
                ),
                matched_phrases=overlap[:4],
                source="manual-index",
                category=entry.category,
            )
        )
    return candidates


def _is_same_family(a: TokenCandidate, b: TokenCandidate) -> bool:
    return a.category is not None and a.category == b.category


def _manual_tokens_for_layer(layer: str) -> set[str]:
    entries, _, _ = build_manual_index()
    return {entry.token for entry in entries if entry.layer == layer}


def _resolve_artifacts(prompt: str, query_text: str) -> tuple[list[TokenCandidate], bool, str | None, list[InterpretationOption]]:
    valid = {item["token"] for item in ARTIFACT_RULES}
    candidates = _dedupe_candidates(
        _find_explicit_tokens(prompt, valid)
        + _match_rules(prompt, ARTIFACT_RULES)
        + _manual_index_candidates(query_text, "artifact")
    )
    if not candidates:
        return candidates, False, None, []
    if any(item.confidence >= 0.98 for item in candidates):
        return candidates, False, None, []

    top = candidates[0]
    second = candidates[1] if len(candidates) > 1 else None
    if second is None:
        return candidates, False, None, []

    confidence_gap = top.confidence - second.confidence
    if confidence_gap >= 0.15:
        return candidates, False, None, []
    if _is_same_family(top, second) and confidence_gap >= 0.12:
        return candidates, False, None, []

    options = [
        InterpretationOption(
            label=f"[{item.token}]",
            artifact=item.token,
            confidence=item.confidence,
            rationale=item.reason,
        )
        for item in candidates[:4]
    ]
    return (
        candidates,
        True,
        "Multiple artifact tokens fit and they imply materially different interface or system shapes.",
        options,
    )


def _resolve_non_artifact(prompt: str, rules: list[dict[str, Any]]) -> list[TokenCandidate]:
    valid = {item["token"] for item in rules}
    layer = {
        "contract": "authority",
        "canonical-reference": "authority",
        "single-source-of-truth": "authority",
        "normative-specification": "authority",
        "production-ready": "boundary_state",
        "deployment-ready": "boundary_state",
        "launch-ready": "boundary_state",
        "handoff-ready": "boundary_state",
        "audit-ready": "boundary_state",
        "agent-safe": "assurance",
        "tool-use-safe": "assurance",
        "traceable": "assurance",
        "eval-ready": "assurance",
        "prompt-regression-tested": "assurance",
        "observable": "assurance",
        "WCAG-2.2-AA-conformant": "assurance",
        "acceptance-manifest": "evidence",
        "interpretation-trace": "evidence",
        "prompt-provenance-manifest": "evidence",
        "approval-gate": "gate",
        "ambiguity-gate": "gate",
        "confidence-gate": "gate",
        "preflight-check": "gate",
    }[rules[0]["token"]]

    return _resolve_non_artifact_for_layer(prompt, prompt, valid, rules, layer)


def _resolve_non_artifact_for_layer(
    prompt: str,
    query_text: str,
    valid: set[str],
    rules: list[dict[str, Any]],
    layer: str,
) -> list[TokenCandidate]:
    return _dedupe_candidates(
        _find_explicit_tokens(prompt, valid)
        + _match_rules(prompt, rules)
        + _manual_index_candidates(query_text, layer, valid_tokens=valid)
    )


def _resolve_runtime_layer(prompt: str, query_text: str, layer: str, rules: list[dict[str, Any]] | None = None) -> list[TokenCandidate]:
    valid = _manual_tokens_for_layer(layer)
    rule_candidates = _match_rules(prompt, rules or [])
    explicit_candidates = _find_explicit_tokens(prompt, valid)
    manual_candidates = _manual_index_candidates(query_text, layer, valid_tokens=valid)
    return _dedupe_candidates(explicit_candidates + rule_candidates + manual_candidates)


def _select_top_tokens(candidates: list[TokenCandidate], max_tokens: int = 3) -> list[str]:
    return [item.token for item in candidates[:max_tokens]]


def _select_tokens_for_intent(
    intent: PromptIntent,
    artifact_candidates: list[TokenCandidate],
    runtime_candidates: list[TokenCandidate],
    authority_candidates: list[TokenCandidate],
    boundary_state_candidates: list[TokenCandidate],
    assurance_candidates: list[TokenCandidate],
    gate_candidates: list[TokenCandidate],
    evidence_candidates: list[TokenCandidate],
) -> dict[str, list[str]]:
    limits = INTENT_SELECTION_LIMITS.get(intent.mode, INTENT_SELECTION_LIMITS["mixed_ambiguous"])
    return {
        "artifact": _select_top_tokens(artifact_candidates, max_tokens=limits["artifact"]),
        "runtime": _select_top_tokens(runtime_candidates, max_tokens=limits["runtime"]),
        "authority": _select_top_tokens(authority_candidates, max_tokens=limits["authority"]),
        "boundary_state": _select_top_tokens(boundary_state_candidates, max_tokens=limits["boundary_state"]),
        "assurance": _select_top_tokens(assurance_candidates, max_tokens=limits["assurance"]),
        "gate": _select_top_tokens(gate_candidates, max_tokens=limits["gate"]),
        "evidence": _select_top_tokens(evidence_candidates, max_tokens=limits["evidence"]),
    }


def _manual_entry_map() -> dict[tuple[str, str], ManualTokenEntry]:
    entries, _, _ = build_manual_index()
    mapping: dict[tuple[str, str], ManualTokenEntry] = {}
    for entry in entries:
        mapping.setdefault((entry.layer, entry.token), entry)
    return mapping


def _summarize_manual_entry(layer: str, candidate: TokenCandidate) -> str:
    entry = _manual_entry_map().get((layer, candidate.token))
    if entry:
        excerpt = " ".join(entry.text.split())
        if len(excerpt) > 220:
            excerpt = excerpt[:217].rstrip() + "..."
        section = entry.section or entry.layer
        return f"{section}: {excerpt}"
    return candidate.reason


def _build_label_grammar(labels: list[str], max_select: int) -> str:
    productions = ['"none"']
    current = "label"
    productions.append(current)
    for _ in range(2, max_select + 1):
        current = current + ' "," label'
        productions.append(current)
    quoted_labels = " | ".join(f'"{label}"' for label in labels)
    return f'root ::= {" | ".join(productions)}\nlabel ::= {quoted_labels}'


def _extract_label_selection(raw_text: str, labels: list[str], max_select: int) -> list[str]:
    if re.search(r"\bnone\b", raw_text, re.IGNORECASE):
        return []
    label_re = re.compile(r"\b(" + "|".join(re.escape(label) for label in labels) + r")\b")
    found: list[str] = []
    for match in label_re.finditer(raw_text):
        label = match.group(1)
        if label not in found:
            found.append(label)
        if len(found) >= max_select:
            break
    return found


def _rerank_layer_with_textgen(
    layer: str,
    prompt: str,
    context: dict[str, Any],
    intent: PromptIntent,
    candidates: list[TokenCandidate],
    max_select: int,
) -> tuple[list[str] | None, str | None]:
    if not _textgen_enabled() or max_select <= 0 or not candidates:
        return None, None
    layer_candidates = candidates[:GUIDE_RERANK_MAX_CANDIDATES]
    if not layer_candidates:
        return None, None

    labels = [chr(ord("A") + index) for index in range(len(layer_candidates))]
    label_to_token = {label: candidate.token for label, candidate in zip(labels, layer_candidates)}
    candidate_lines = []
    for label, candidate in zip(labels, layer_candidates):
        candidate_lines.append(
            f"{label}. [{candidate.token}] -- {_summarize_manual_entry(layer, candidate)}"
        )

    context_summary = "; ".join(_context_lines(context)) or "none"
    layer_name = layer.replace("_", " ")
    instruction = (
        "You are selecting guide-grounded token lifts for a prompt enhancement hook.\n"
        "Choose only from the provided guide candidates.\n"
        f"Return up to {max_select} labels for the best {layer_name} tokens, comma-separated in best-first order.\n"
        "Return none if nothing should be applied.\n\n"
        f"Prompt: {prompt}\n"
        f"Intent: {intent.mode}\n"
        f"Context: {context_summary}\n"
        f"Layer: {layer_name}\n\n"
        "Guide candidates:\n"
        + "\n".join(candidate_lines)
        + "\n\nAnswer:"
    )
    payload = {
        "model": TEXTGEN_MODEL,
        "prompt": instruction,
        "max_tokens": 16,
        "temperature": 0,
        "enable_thinking": False,
        "reasoning_effort": "low",
        "grammar_string": _build_label_grammar(labels, max_select=min(max_select, 3)),
    }
    request = urllib.request.Request(
        TEXTGEN_COMPLETIONS_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=8) as response:
            raw = response.read().decode("utf-8")
    except (OSError, urllib.error.URLError, urllib.error.HTTPError, TimeoutError):
        return None, None

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return None, None
    choices = data.get("choices")
    if not isinstance(choices, list) or not choices:
        return None, None
    text = choices[0].get("text", "")
    if not isinstance(text, str):
        return None, None
    selected_labels = _extract_label_selection(text, labels, max_select=max_select)
    if not selected_labels:
        return None, None
    selected_tokens = [label_to_token[label] for label in selected_labels if label in label_to_token]
    if not selected_tokens:
        return None, None
    debug = (
        f"{layer}: guide rerank selected "
        + ", ".join(f"[{token}]" for token in selected_tokens)
        + " from "
        + ", ".join(f"[{candidate.token}]" for candidate in layer_candidates)
    )
    return selected_tokens, debug


def _guide_rerank_selected_tokens(
    prompt: str,
    context: dict[str, Any],
    intent: PromptIntent,
    artifact_candidates: list[TokenCandidate],
    runtime_candidates: list[TokenCandidate],
    authority_candidates: list[TokenCandidate],
    boundary_state_candidates: list[TokenCandidate],
    assurance_candidates: list[TokenCandidate],
    gate_candidates: list[TokenCandidate],
    evidence_candidates: list[TokenCandidate],
    selected_tokens: dict[str, list[str]],
) -> tuple[dict[str, list[str]], list[str]]:
    reranked = {key: list(value) for key, value in selected_tokens.items()}
    debug_lines: list[str] = []
    limits = INTENT_SELECTION_LIMITS.get(intent.mode, INTENT_SELECTION_LIMITS["mixed_ambiguous"])
    candidate_map = {
        "artifact": artifact_candidates,
        "runtime": runtime_candidates,
        "authority": authority_candidates,
        "boundary_state": boundary_state_candidates,
        "assurance": assurance_candidates,
        "gate": gate_candidates,
        "evidence": evidence_candidates,
    }
    for layer, candidates in candidate_map.items():
        limit = limits[layer]
        if limit <= 0 or not candidates:
            continue
        chosen, debug = _rerank_layer_with_textgen(layer, prompt, context, intent, candidates, max_select=limit)
        if chosen:
            reranked[layer] = chosen
        if debug:
            debug_lines.append(debug)
    return reranked, debug_lines


def _build_layer_rerank_task(
    layer: str,
    prompt: str,
    context: dict[str, Any],
    intent: PromptIntent,
    candidates: list[TokenCandidate],
    max_select: int,
) -> dict[str, Any] | None:
    if max_select <= 0 or not candidates:
        return None
    layer_candidates = candidates[:GUIDE_RERANK_MAX_CANDIDATES]
    if not layer_candidates:
        return None

    labels = [chr(ord("A") + index) for index in range(len(layer_candidates))]
    label_to_token = {label: candidate.token for label, candidate in zip(labels, layer_candidates)}
    candidate_lines = []
    for label, candidate in zip(labels, layer_candidates):
        candidate_lines.append(
            f"{label}. [{candidate.token}] -- {_summarize_manual_entry(layer, candidate)}"
        )

    context_summary = "; ".join(_context_lines(context)) or "none"
    layer_name = layer.replace("_", " ")
    instruction = (
        "You are selecting guide-grounded token lifts for a prompt enhancement hook.\n"
        "Choose only from the provided guide candidates.\n"
        f"Return up to {max_select} labels for the best {layer_name} tokens, comma-separated in best-first order.\n"
        "Return none if nothing should be applied.\n\n"
        f"Prompt: {prompt}\n"
        f"Intent: {intent.mode}\n"
        f"Context: {context_summary}\n"
        f"Layer: {layer_name}\n\n"
        "Guide candidates:\n"
        + "\n".join(candidate_lines)
        + "\n\nAnswer:"
    )
    grammar_limit = min(max_select, 3)
    payload = {
        "model": TEXTGEN_MODEL,
        "prompt": instruction,
        "max_tokens": 16,
        "temperature": 0,
        "enable_thinking": False,
        "reasoning_effort": "low",
        "grammar_string": _build_label_grammar(labels, max_select=grammar_limit),
    }
    return {
        "task_id": layer,
        "layer": layer,
        "max_select": max_select,
        "labels": labels,
        "label_to_token": label_to_token,
        "candidate_tokens": [candidate.token for candidate in layer_candidates],
        "payload": payload,
    }


def build_textgen_rerank_tasks(result: PromptWorkbenchResult) -> list[dict[str, Any]]:
    if result.intent.mode not in INTENT_REWRITE_MODES:
        return []
    limits = INTENT_SELECTION_LIMITS.get(result.intent.mode, INTENT_SELECTION_LIMITS["mixed_ambiguous"])
    candidate_map = {
        "artifact": result.artifact_candidates,
        "runtime": result.runtime_candidates,
        "authority": result.authority_candidates,
        "boundary_state": result.boundary_state_candidates,
        "assurance": result.assurance_candidates,
        "gate": result.gate_candidates,
        "evidence": result.evidence_candidates,
    }
    tasks: list[dict[str, Any]] = []
    for layer, candidates in candidate_map.items():
        task = _build_layer_rerank_task(
            layer,
            result.raw_prompt,
            result.context,
            result.intent,
            candidates,
            max_select=limits[layer],
        )
        if task:
            tasks.append(task)
    return tasks


def parse_textgen_rerank_task_response(task: dict[str, Any], response_text: str) -> tuple[str, list[str], str] | None:
    labels = task.get("labels")
    label_to_token = task.get("label_to_token")
    layer = task.get("layer")
    max_select = task.get("max_select")
    candidate_tokens = task.get("candidate_tokens")
    if not isinstance(labels, list) or not isinstance(label_to_token, dict):
        return None
    if not isinstance(layer, str) or not isinstance(max_select, int):
        return None
    candidate_text = response_text
    try:
        data = json.loads(response_text)
    except json.JSONDecodeError:
        data = None
    if isinstance(data, dict):
        choices = data.get("choices")
        if isinstance(choices, list) and choices:
            first = choices[0]
            if isinstance(first, dict):
                choice_text = first.get("text")
                if isinstance(choice_text, str) and choice_text.strip():
                    candidate_text = choice_text

    selected_labels = _extract_label_selection(candidate_text, labels, max_select=max_select)
    if not selected_labels:
        return None
    selected_tokens = [label_to_token[label] for label in selected_labels if label in label_to_token]
    if not selected_tokens:
        return None
    debug = (
        f"{layer}: guide rerank selected "
        + ", ".join(f"[{token}]" for token in selected_tokens)
        + " from "
        + ", ".join(f"[{token}]" for token in candidate_tokens or [])
    )
    return layer, selected_tokens, debug


def apply_selected_token_overrides(
    result: PromptWorkbenchResult,
    overrides: dict[str, list[str]],
    selection_debug: list[str] | None = None,
) -> PromptWorkbenchResult:
    for layer, tokens in overrides.items():
        if layer in result.selected_tokens and tokens:
            result.selected_tokens[layer] = list(tokens)
    if _needs_acceptance_manifest(result.selected_tokens) and "acceptance-manifest" not in result.selected_tokens["evidence"]:
        result.selected_tokens["evidence"].append("acceptance-manifest")
    result.selection_debug = selection_debug or []
    result.rewrite_applied = result.intent.mode in INTENT_REWRITE_MODES
    result.enhanced_prompt, result.operative_prompt = _build_enhanced_prompt(
        raw_prompt=result.raw_prompt,
        selected_tokens=result.selected_tokens,
        requires_disambiguation=result.requires_disambiguation,
        options=result.candidate_interpretations,
        rewrite_applied=result.rewrite_applied,
    )
    result.debug_summary = _make_debug_summary(result)
    return result


def _needs_acceptance_manifest(selected_tokens: dict[str, list[str]]) -> bool:
    return bool(
        selected_tokens["boundary_state"]
        or selected_tokens["assurance"]
        or selected_tokens["authority"]
        or selected_tokens["runtime"]
        or selected_tokens["gate"]
    )


def _make_debug_summary(result: PromptWorkbenchResult) -> list[str]:
    lines = [
        f"Intent: {result.intent.mode} {result.intent.confidence:.2f}/{result.intent.source}",
        f"Intent reason: {result.intent.reason}",
        f"Artifact candidates: {', '.join(f'[{item.token}] {item.confidence:.2f}/{item.source}' for item in result.artifact_candidates[:5]) or 'none'}",
        f"Runtime candidates: {', '.join(f'[{item.token}] {item.confidence:.2f}/{item.source}' for item in result.runtime_candidates[:5]) or 'none'}",
        f"Authority candidates: {', '.join(f'[{item.token}] {item.confidence:.2f}/{item.source}' for item in result.authority_candidates[:5]) or 'none'}",
        f"Boundary-state candidates: {', '.join(f'[{item.token}] {item.confidence:.2f}/{item.source}' for item in result.boundary_state_candidates[:5]) or 'none'}",
        f"Assurance candidates: {', '.join(f'[{item.token}] {item.confidence:.2f}/{item.source}' for item in result.assurance_candidates[:5]) or 'none'}",
        f"Gate candidates: {', '.join(f'[{item.token}] {item.confidence:.2f}/{item.source}' for item in result.gate_candidates[:5]) or 'none'}",
        f"Evidence candidates: {', '.join(f'[{item.token}] {item.confidence:.2f}/{item.source}' for item in result.evidence_candidates[:5]) or 'none'}",
    ]
    if not result.rewrite_applied:
        lines.append(f"Operative prompt unchanged: intent mode {result.intent.mode} suppressed token lift.")
    lines.extend(f"Selection: {line}" for line in result.selection_debug)
    if result.requires_disambiguation and result.ambiguity_reason:
        lines.append(f"Disambiguation required: {result.ambiguity_reason}")
    return lines


def _format_token_lines(selected_tokens: dict[str, list[str]]) -> list[str]:
    lines: list[str] = []
    if selected_tokens["artifact"]:
        lines.append(f"ARTIFACT: {' '.join(f'[{token}]' for token in selected_tokens['artifact'])}")
    if selected_tokens["runtime"]:
        lines.append(f"RUNTIME: {' '.join(f'[{token}]' for token in selected_tokens['runtime'])}")
    if selected_tokens["authority"]:
        lines.append(f"AUTHORITY: {' '.join(f'[{token}]' for token in selected_tokens['authority'])}")
    if selected_tokens["boundary_state"]:
        lines.append(f"TARGET STATE: {' '.join(f'[{token}]' for token in selected_tokens['boundary_state'])}")
    if selected_tokens["assurance"]:
        lines.append(f"ASSURANCE: {' '.join(f'[{token}]' for token in selected_tokens['assurance'])}")
    if selected_tokens["gate"]:
        lines.append(f"GATES: {' '.join(f'[{token}]' for token in selected_tokens['gate'])}")
    if selected_tokens["evidence"]:
        lines.append(f"EVIDENCE: {' '.join(f'[{token}]' for token in selected_tokens['evidence'])}")
    return lines


def _visibility_summary(result: PromptWorkbenchResult) -> str:
    if not result.rewrite_applied:
        return f"intent {result.intent.mode}; no operative lift"
    if result.requires_disambiguation and result.candidate_interpretations:
        options = ", ".join(f"[{item.artifact}]" for item in result.candidate_interpretations[:3])
        return f"ambiguous artifact interpretation; choose among {options}"

    visible_bits: list[str] = []
    if result.selected_tokens["artifact"]:
        visible_bits.append("artifact " + " ".join(f"[{token}]" for token in result.selected_tokens["artifact"]))
    if result.selected_tokens["runtime"]:
        visible_bits.append("runtime " + " ".join(f"[{token}]" for token in result.selected_tokens["runtime"]))
    if result.selected_tokens["authority"]:
        visible_bits.append("authority " + " ".join(f"[{token}]" for token in result.selected_tokens["authority"]))
    if result.selected_tokens["boundary_state"]:
        visible_bits.append("state " + " ".join(f"[{token}]" for token in result.selected_tokens["boundary_state"]))
    if result.selected_tokens["assurance"]:
        visible_bits.append("assurance " + " ".join(f"[{token}]" for token in result.selected_tokens["assurance"][:3]))
    if result.selected_tokens["gate"]:
        visible_bits.append("gates " + " ".join(f"[{token}]" for token in result.selected_tokens["gate"][:3]))
    if not visible_bits:
        return "no strong token lift"
    return "; ".join(visible_bits)


def _build_enhanced_prompt(
    raw_prompt: str,
    selected_tokens: dict[str, list[str]],
    requires_disambiguation: bool,
    options: list[InterpretationOption],
    rewrite_applied: bool,
) -> tuple[str, str]:
    if not rewrite_applied:
        return raw_prompt.strip(), raw_prompt.strip()
    lines = [raw_prompt.strip(), "", "[PROMPT-WORKBENCH ENHANCEMENT]"]
    lines.extend(_format_token_lines(selected_tokens))
    if requires_disambiguation and options:
        lines.append("")
        lines.append("AMBIGUITY: Do not proceed with substantive work yet.")
        lines.append("Ask the user to choose the best artifact interpretation from:")
        for option in options:
            lines.append(f"- [{option.artifact}] ({option.confidence:.2f}): {option.rationale}")
    enhanced = "\n".join(line for line in lines if line is not None).strip()
    operative = enhanced
    return enhanced, operative


def run_prompt_workbench(raw_prompt: str, context: dict[str, Any] | None = None) -> PromptWorkbenchResult:
    context = context or {}
    prompt = raw_prompt.strip()
    entries, _, _ = build_manual_index()
    intent = _infer_prompt_intent(prompt)
    query_text = _build_inference_query(prompt, context)
    artifact_candidates, requires_disambiguation, ambiguity_reason, candidate_interpretations = _resolve_artifacts(prompt, query_text)
    runtime_candidates = _resolve_runtime_layer(prompt, query_text, "runtime", RUNTIME_RULES)
    authority_candidates = _resolve_non_artifact_for_layer(
        prompt,
        query_text,
        {item["token"] for item in AUTHORITY_RULES},
        AUTHORITY_RULES,
        "authority",
    )
    boundary_state_candidates = _resolve_non_artifact_for_layer(
        prompt,
        query_text,
        {item["token"] for item in BOUNDARY_STATE_RULES},
        BOUNDARY_STATE_RULES,
        "boundary_state",
    )
    assurance_candidates = _resolve_non_artifact_for_layer(
        prompt,
        query_text,
        {item["token"] for item in ASSURANCE_RULES},
        ASSURANCE_RULES,
        "assurance",
    )
    gate_candidates = _resolve_non_artifact_for_layer(
        prompt,
        query_text,
        {item["token"] for item in GATE_RULES},
        GATE_RULES,
        "gate",
    )
    evidence_candidates = _resolve_non_artifact_for_layer(
        prompt,
        query_text,
        {item["token"] for item in EVIDENCE_RULES},
        EVIDENCE_RULES,
        "evidence",
    )

    selected_tokens = _select_tokens_for_intent(
        intent,
        artifact_candidates,
        runtime_candidates,
        authority_candidates,
        boundary_state_candidates,
        assurance_candidates,
        gate_candidates,
        evidence_candidates,
    )
    selection_debug: list[str] = []

    if intent.mode in INTENT_REWRITE_MODES:
        selected_tokens, selection_debug = _guide_rerank_selected_tokens(
            prompt,
            context,
            intent,
            artifact_candidates,
            runtime_candidates,
            authority_candidates,
            boundary_state_candidates,
            assurance_candidates,
            gate_candidates,
            evidence_candidates,
            selected_tokens,
        )

    if _needs_acceptance_manifest(selected_tokens) and "acceptance-manifest" not in selected_tokens["evidence"]:
        selected_tokens["evidence"].append("acceptance-manifest")
        evidence_candidates = _dedupe_candidates(
            evidence_candidates
            + [
                TokenCandidate(
                    token="acceptance-manifest",
                    confidence=0.9,
                    reason="Boundary-state enhancement implies an acceptance-manifest for visible proof.",
                    matched_phrases=["implicit acceptance-manifest"],
                    category="evidence",
                )
            ]
        )

    rewrite_applied = intent.mode in INTENT_REWRITE_MODES
    enhanced_prompt, operative_prompt = _build_enhanced_prompt(
        raw_prompt=prompt,
        selected_tokens=selected_tokens,
        requires_disambiguation=requires_disambiguation,
        options=candidate_interpretations,
        rewrite_applied=rewrite_applied,
    )
    result = PromptWorkbenchResult(
        raw_prompt=prompt,
        context={"manual_sources": MANUAL_SOURCES, "manual_index_entry_count": len(entries), **context},
        intent=intent,
        artifact_candidates=artifact_candidates,
        runtime_candidates=runtime_candidates,
        authority_candidates=authority_candidates,
        boundary_state_candidates=boundary_state_candidates,
        assurance_candidates=assurance_candidates,
        gate_candidates=gate_candidates,
        evidence_candidates=evidence_candidates,
        selected_tokens=selected_tokens,
        rewrite_applied=rewrite_applied,
        requires_disambiguation=requires_disambiguation,
        ambiguity_reason=ambiguity_reason,
        candidate_interpretations=candidate_interpretations,
        enhanced_prompt=enhanced_prompt,
        operative_prompt=operative_prompt,
        debug_summary=[],
        selection_debug=selection_debug,
    )
    result.debug_summary = _make_debug_summary(result)
    return result


def make_hook_message(result: PromptWorkbenchResult) -> str:
    lines = [
        "[PROMPT-WORKBENCH]",
        "Treat the enhanced interpretation below as the operative prompt for this turn.",
        "If ambiguity is marked, pause and ask the user to choose before doing substantive work.",
        f"Visibility rule: begin your next response with `Prompt workbench: {_visibility_summary(result)}`.",
        "",
        "RAW PROMPT:",
        result.raw_prompt,
        "",
        "ENHANCED INTERPRETATION:",
        result.enhanced_prompt,
        "",
        "DEBUG SUMMARY:",
    ]
    lines.extend(f"- {line}" for line in result.debug_summary)
    if result.requires_disambiguation and result.candidate_interpretations:
        lines.append("")
        lines.append("DISAMBIGUATION OPTIONS:")
        lines.extend(
            f"- [{item.artifact}] ({item.confidence:.2f}): {item.rationale}"
            for item in result.candidate_interpretations
        )
    return "\n".join(lines).strip()

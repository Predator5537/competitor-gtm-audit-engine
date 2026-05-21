from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import List, Literal

Confidence = Literal["confirmed", "likely", "inferred"]
Category = Literal[
    "website",
    "careers",
    "docs",
    "integrations",
    "product",
    "technographic",
    "advertising",
    "sales_outreach",
    "content",
]

ALLOWED_CONFIDENCE = {"confirmed", "likely", "inferred"}
ALLOWED_CATEGORIES = {
    "website",
    "careers",
    "docs",
    "integrations",
    "product",
    "technographic",
    "advertising",
    "sales_outreach",
    "content",
}


@dataclass(frozen=True)
class EvidenceItem:
    category: Category
    signal: str
    source: str
    evidence_snippet: str
    confidence: Confidence
    gtm_implication: str

    @staticmethod
    def from_dict(data: dict) -> "EvidenceItem":
        required = [
            "category",
            "signal",
            "source",
            "evidence_snippet",
            "confidence",
            "gtm_implication",
        ]
        missing = [k for k in required if k not in data]
        if missing:
            raise ValueError(f"Evidence item missing required fields: {missing}")
        category = data["category"]
        confidence = data["confidence"]
        if category not in ALLOWED_CATEGORIES:
            raise ValueError(f"Invalid category: {category}")
        if confidence not in ALLOWED_CONFIDENCE:
            raise ValueError(f"Invalid confidence: {confidence}")
        values = {k: str(data[k]).strip() for k in required}
        for key, value in values.items():
            if not value:
                raise ValueError(f"Evidence field '{key}' must be non-empty")
        return EvidenceItem(**values)


@dataclass(frozen=True)
class ResearchNotes:
    version: str
    competitor_name: str
    audience: str
    timebox_minutes: int
    sources_checked: List[str]
    evidence_items: List[EvidenceItem]
    recommendation: str

    @staticmethod
    def from_dict(data: dict) -> "ResearchNotes":
        required = [
            "version",
            "competitor_name",
            "audience",
            "timebox_minutes",
            "sources_checked",
            "evidence_items",
            "recommendation",
        ]
        missing = [k for k in required if k not in data]
        if missing:
            raise ValueError(f"Research notes missing required fields: {missing}")
        if data["version"] != "1.0.0":
            raise ValueError("Unsupported version. Expected 1.0.0")
        if not isinstance(data["timebox_minutes"], int) or not (1 <= data["timebox_minutes"] <= 60):
            raise ValueError("timebox_minutes must be an integer between 1 and 60")
        sources = data["sources_checked"]
        if not isinstance(sources, list) or not sources:
            raise ValueError("sources_checked must be a non-empty list")
        clean_sources = [str(s).strip() for s in sources if str(s).strip()]
        if not clean_sources:
            raise ValueError("sources_checked contains no usable values")
        evidence_raw = data["evidence_items"]
        if not isinstance(evidence_raw, list) or not evidence_raw:
            raise ValueError("evidence_items must be a non-empty list")
        evidence = [EvidenceItem.from_dict(item) for item in evidence_raw]
        competitor_name = str(data["competitor_name"]).strip()
        audience = str(data["audience"]).strip()
        recommendation = str(data["recommendation"]).strip()
        if not competitor_name or not audience or not recommendation:
            raise ValueError("competitor_name, audience, and recommendation must be non-empty")
        return ResearchNotes(
            version=data["version"],
            competitor_name=competitor_name,
            audience=audience,
            timebox_minutes=data["timebox_minutes"],
            sources_checked=clean_sources,
            evidence_items=evidence,
            recommendation=recommendation,
        )


def load_notes(path: Path) -> ResearchNotes:
    with path.open("r", encoding="utf-8") as fh:
        payload = json.load(fh)
    return ResearchNotes.from_dict(payload)


def build_markdown(notes: ResearchNotes) -> str:
    tools_lines = []
    implication_lines = []
    for item in notes.evidence_items:
        tools_lines.append(
            f"- {item.signal} — found via {item.category} source ({item.source}) — {item.confidence}."
        )
        implication_lines.append(
            f"- {item.gtm_implication} (based on: {item.signal}; confidence: {item.confidence})."
        )
    sources_lines = [f"- {src}" for src in notes.sources_checked]
    content = [
        f"# {notes.competitor_name} GTM Audit",
        "",
        f"Audience: {notes.audience}",
        f"Timebox: {notes.timebox_minutes} minutes",
        "",
        "## Tools identified",
        *tools_lines,
        "",
        "## What this suggests",
        *implication_lines,
        "",
        "## Recommendation for [Company]",
        f"- {notes.recommendation}",
        "",
        "## Sources checked",
        *sources_lines,
        "",
    ]
    return "
".join(content)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a competitor GTM audit markdown brief")
    parser.add_argument("--input", required=True, help="Path to research_notes.json")
    parser.add_argument("--output", required=True, help="Path to output markdown file")
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")
    notes = load_notes(input_path)
    markdown = build_markdown(notes)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(markdown, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

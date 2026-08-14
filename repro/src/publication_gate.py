"""Fail-closed publication and evidence-integrity gate for the C1 audit."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


EXPECTED_REPOSITORY = "icml26-optimal-transport-guided-stochastic-control"
EXPECTED_PAPER_ID = "Pf2erYy0yY"
EXPECTED_TITLE = "Optimal Transport–Guided Stochastic Control for Graph Combinatorial Optimization"
IGNORED_SCAN_DIRS = {
    ".git",
    ".venv",
    ".uv-cache",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
}


def load_json(root: Path, relative: str) -> dict[str, object]:
    value = json.loads((root / relative).read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {relative}")
    return value


def text_files(root: Path) -> list[Path]:
    return [
        path
        for path in root.rglob("*")
        if path.is_file()
        and not any(part in IGNORED_SCAN_DIRS for part in path.parts)
        and path.suffix.lower() not in {".png", ".pdf", ".svg"}
    ]


def verify(root: Path) -> dict[str, object]:
    readme = (root / "README.md").read_text(encoding="utf-8")
    status = (root / "STATUS.md").read_text(encoding="utf-8")
    claims = (root / "docs/CLAIM_EVIDENCE.md").read_text(encoding="utf-8")
    branches = (root / "docs/BRANCH_AUDIT.md").read_text(encoding="utf-8")
    sources = load_json(root, "sources.json")
    summary = load_json(root, "outputs/qubo_summary.json")
    verification = load_json(root, "outputs/verification.json")

    paper = sources["paper"]
    correction = sources["legacy_identifier_correction"]
    source_checks = {
        "paper_id": paper["openreview_id"] == EXPECTED_PAPER_ID,
        "paper_title": paper["title"] == EXPECTED_TITLE,
        "authors": paper["authors"] == ["Yang Huang", "Yifan Zhang", "Jian Cheng"],
        "primary_urls": all(
            value.startswith("https://openreview.net/")
            for value in (paper["openreview_url"], paper["submitted_pdf_url"], paper["published_pdf_url"])
        ),
        "legacy_id_corrected": correction["incorrect_id"] == "2605.10917"
        and correction["incorrect_id_title"] != EXPECTED_TITLE
        and "not used" in correction["reason"],
        "no_unverified_mirror": sources["source_access"]["unverified_mirrors_used"] is False,
    }

    text_hits: dict[str, list[str]] = {}
    patterns = {
        "absolute_path": re.compile(r"/(?:Users|home)/"),
        "hf_token": re.compile(r"\bhf_[A-Za-z0-9]{20,}\b"),
        "private_key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    }
    for path in text_files(root):
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for name, pattern in patterns.items():
            if pattern.search(content):
                text_hits.setdefault(name, []).append(str(path.relative_to(root)))

    checks = {
        "repository_name": EXPECTED_REPOSITORY in readme
        and EXPECTED_REPOSITORY in status
        and 'name = "icml26-optimal-transport-guided-stochastic-control"'
        in (root / "pyproject.toml").read_text(encoding="utf-8"),
        "paper_record": all(source_checks.values()),
        "c1_summary": summary["no_gap"] is True
        and summary["vertex_property"] is True
        and summary["naive_gap"] is True,
        "independent_verifier": verification["all_checks_pass"] is True
        and all(verification["checks"].values()),
        "claim_boundaries": "C2" in claims
        and "C3" in claims
        and "NOT_REPRODUCED_LOCALLY" in claims,
        "publication_docs": all(
            (root / relative).is_file()
            for relative in (
                "STATUS.md",
                "docs/CLAIM_EVIDENCE.md",
                "docs/BRANCH_AUDIT.md",
                "docs/SOURCE_AUDIT.md",
                "docs/PUBLICATION_GATE.md",
                "docs/research_log.md",
            )
        ),
        "citation_and_thanks": "@inproceedings{huang2026optimal" in readme
        and "## Thank you" in readme,
        "branch_normalization": "`master`" in branches and "`main`" in branches,
        "no_top_level_trackio": not (root / ".trackio").exists(),
        "no_hygiene_hits": not text_hits,
    }
    report = {
        "publication_gate_passed": all(checks.values()),
        "repository": EXPECTED_REPOSITORY,
        "paper": EXPECTED_PAPER_ID,
        "checks": checks,
        "source_checks": source_checks,
        "hygiene_hits": text_hits,
        "claim_statuses": {
            "claim1": "VERIFIED_SCOPED",
            "claim2": "NOT_REPRODUCED_LOCALLY",
            "claim3": "NOT_REPRODUCED_LOCALLY",
        },
    }
    destination = root / "outputs/publication_gate.json"
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--skip-producers", action="store_true")
    args = parser.parse_args()
    result = verify(args.root.resolve())
    raise SystemExit(0 if result["publication_gate_passed"] else 1)


if __name__ == "__main__":
    main()

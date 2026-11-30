"""Build the contest answer document from the core and boundary catalogs."""

from __future__ import annotations

import json
from pathlib import Path

from fofa_nl2query.boundary.special import boundary_answers
from fofa_nl2query.core.mappings import core_answers
from fofa_nl2query.foundation.checks import lint_query

ROOT = Path(__file__).resolve().parents[3]
QUESTIONS_PATH = ROOT / "exam" / "questions.json"
ANSWERS_PATH = ROOT / "答案.json"
PACKAGE_ID = "pkg-08e82c8d"
CONTESTANT_NAME = "何明鑫"


def load_questions(path: Path | None = None) -> list[dict[str, str]]:
    payload = json.loads((path or QUESTIONS_PATH).read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise ValueError("questions file must be a JSON array")
    return payload


def build_document(questions: list[dict[str, str]] | None = None) -> dict:
    questions = questions if questions is not None else load_questions()
    catalog = _catalog()
    seen: set[str] = set()
    rows: list[dict[str, str]] = []
    for item in questions:
        qid = item["题号"]
        if qid in seen:
            raise ValueError(f"duplicate question id: {qid}")
        seen.add(qid)
        try:
            query = catalog[qid]
        except KeyError as exc:
            raise KeyError(f"no conversion for {qid}") from exc
        problems = lint_query(query)
        if problems:
            raise ValueError(f"{qid} failed lint: {problems}")
        rows.append({"题号": qid, "查询语句": query})
    extra = sorted(set(catalog) - seen)
    if extra:
        raise ValueError(f"catalog contains unknown ids: {extra}")
    return {"选手名称": CONTESTANT_NAME, "参赛包编号": PACKAGE_ID, "答案": rows}


def write_answers(path: Path | None = None) -> Path:
    destination = path or ANSWERS_PATH
    document = build_document()
    text = json.dumps(document, ensure_ascii=False, indent=2) + "\n"
    destination.write_text(text, encoding="utf-8")
    return destination


def _catalog() -> dict[str, str]:
    core = core_answers()
    boundary = boundary_answers()
    overlap = sorted(set(core) & set(boundary))
    if overlap:
        raise ValueError(f"core and boundary both define {overlap}")
    return {**core, **boundary}


if __name__ == "__main__":
    print(write_answers())

"""Wrap-up tests: the submission document covers the exam set."""

import json

from fofa_nl2query.foundation.checks import UNCONVERTIBLE, lint_query
from fofa_nl2query.wrapup.build import (
    ANSWERS_PATH,
    CONTESTANT_NAME,
    PACKAGE_ID,
    build_document,
    load_questions,
)


def test_document_matches_question_ids_and_package():
    questions = load_questions()
    document = build_document(questions)
    assert CONTESTANT_NAME == "何明鑫"
    assert document["选手名称"] == "何明鑫"
    assert document["参赛包编号"] == PACKAGE_ID
    ids = [item["题号"] for item in questions]
    assert [row["题号"] for row in document["答案"]] == ids
    assert len(ids) == len(set(ids)) == 100
    fixed = [row["题号"] for row in document["答案"] if row["查询语句"] == UNCONVERTIBLE]
    assert fixed == ["M091-S009", "M092-S007", "M094-S004", "M095-S010"]
    for row in document["答案"]:
        query = row["查询语句"]
        assert lint_query(query) == []
        assert "```" not in query
        assert "\n" not in query


def test_committed_answer_file_matches_builder():
    document = build_document()
    on_disk = json.loads(ANSWERS_PATH.read_text(encoding="utf-8"))
    assert on_disk == document
    raw = ANSWERS_PATH.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf")
    assert raw.endswith(b"\n")
    assert len(raw) < 8 * 1024 * 1024

"""Wrap-up: assemble and check the submission document.

Acceptance criteria
- The document is one UTF-8 JSON object, not JSONL.
- 参赛包编号 is pkg-08e82c8d.
- 选手名称 stays an empty string until the contestant supplies it.
- 答案 uses each question id from exam/questions.json once, in that order.
- Every 查询语句 is one lint-clean FOFA query or the exact fixed sentence.

Test requirements
- tests/test_04_wrapup.py checks coverage, the empty contestant name, and
  that the committed 答案.json matches the builder.
"""

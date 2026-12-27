from pathlib import Path

import pytest

from ruleengine.explain import explain
from ruleengine.loader import load_file

EXAMPLES = Path(__file__).parent.parent / "examples"


def results(filename):
    data = load_file(str(EXAMPLES / filename))
    return data, [r.evaluate(c) for _, c in data.records for r in data.rules]


@pytest.mark.parametrize(
    "filename, passed, failed, errors",
    [("input.txt", 7, 6, 3), ("nested.txt", 3, 3, 0), ("errors.txt", 0, 0, 3)],
)
def test_counts(filename, passed, failed, errors):
    _, out = results(filename)
    assert sum(r.passed for r in out) == passed
    assert sum(not r.passed and not r.error for r in out) == failed
    assert sum(bool(r.error) for r in out) == errors


def test_bad_lines_are_reported():
    data, _ = results("errors.txt")
    assert len(data.rules) == 3
    assert len(data.records) == 1
    assert len(data.errors) == 4


def test_explain_marks_skipped_branch():
    data, _ = results("input.txt")
    context, rule = data.records[3][1], data.rules[1]
    trace = context.start_trace()
    rule.evaluate(context)
    lines = list(explain(rule.expr, trace))
    assert any("(community_service == 1)  => not evaluated" in line for line in lines)

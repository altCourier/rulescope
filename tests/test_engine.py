from pathlib import Path

import pytest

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

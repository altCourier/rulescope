import pytest

from ruleengine.infix import parse_infix
from ruleengine.parser import parse_expression


@pytest.mark.parametrize(
    "infix, prefix",
    [
        ("gpa >= 3.5 and credits >= 60", "AND >= gpa 3.5 >= credits 60"),
        ("a or b and not c", "OR a AND b NOT c"),
        ("x + y * 2 - 1", "- + x * y 2 1"),
        ("(x + y) * -2", "* + x y -2"),
    ],
)
def test_matches_prefix(infix, prefix):
    assert parse_infix(infix).to_string() == parse_expression(prefix).to_string()


def test_subtraction_without_spaces():
    assert parse_infix("x-1").to_string() == "(x - 1)"

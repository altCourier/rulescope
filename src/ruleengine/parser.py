import re

from .errors import ParseError
from .expr.arithmetic import AddExpr, DivExpr, MulExpr, SubExpr
from .expr.base import Expr
from .expr.leaves import BoolLiteral, NumberLiteral, VariableExpr
from .expr.logical import AndExpr, CompareExpr, NotExpr, OrExpr

BINARY = {
    "+": AddExpr,
    "-": SubExpr,
    "*": MulExpr,
    "/": DivExpr,
    "AND": AndExpr,
    "OR": OrExpr,
}
BOOLEANS = {"true": True, "false": False}
NUMBER = re.compile(r"-?\d+(\.\d+)?")
MAX_DEPTH = 100


def parse_number(token: str) -> int | float | None:
    if not NUMBER.fullmatch(token):
        return None
    return float(token) if "." in token else int(token)


def parse_expression(text: str) -> Expr:
    tokens = text.replace("(", " ( ").replace(")", " ) ").split()
    expr = _parse(tokens, 0)
    if tokens:
        raise ParseError(f"Unexpected '{tokens[0]}' after expression")
    return expr


def _parse(tokens: list[str], depth: int) -> Expr:
    """Consume one expression from the front of tokens."""
    if depth > MAX_DEPTH:
        raise ParseError("Expression is nested too deeply")
    if not tokens:
        raise ParseError("Unexpected end of expression")

    token = tokens.pop(0)

    if token == "(":
        expr = _parse(tokens, depth + 1)
        if not tokens or tokens.pop(0) != ")":
            raise ParseError("Missing ')'")
        return expr
    if token in BINARY:
        left = _parse(tokens, depth + 1)
        right = _parse(tokens, depth + 1)
        return BINARY[token](left, right)
    if token in CompareExpr.OPERATORS:
        left = _parse(tokens, depth + 1)
        right = _parse(tokens, depth + 1)
        return CompareExpr(token, left, right)
    if token == "NOT":
        return NotExpr(_parse(tokens, depth + 1))
    if token in BOOLEANS:
        return BoolLiteral(BOOLEANS[token])

    number = parse_number(token)
    if number is not None:
        return NumberLiteral(number)
    if token.isidentifier():
        return VariableExpr(token)
    raise ParseError(f"Unknown token '{token}'")

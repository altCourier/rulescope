import re

from .errors import ParseError
from .expr.base import Expr
from .expr.leaves import BoolLiteral, NumberLiteral, VariableExpr
from .expr.logical import CompareExpr, NotExpr
from .parser import BINARY, BOOLEANS, parse_number

# Higher numbers bind more tightly
PRECEDENCE = {
    "OR": 1,
    "AND": 2,
    **dict.fromkeys(CompareExpr.OPERATORS, 4),
    "+": 5,
    "-": 5,
    "*": 6,
    "/": 6,
}
NOT_PRECEDENCE = 3
TOKEN = re.compile(r"\d+(?:\.\d+)?|\w+|==|!=|<=|>=|\S")
MAX_TOKENS = 200


def parse_infix(text: str) -> Expr:
    tokens = TOKEN.findall(text)
    if len(tokens) > MAX_TOKENS:
        raise ParseError("Expression is too long")
    expr = _parse(tokens, 0)
    if tokens:
        raise ParseError(f"Unexpected '{tokens[0]}' after expression")
    return expr


def _parse(tokens: list[str], min_precedence: int) -> Expr:
    left = _operand(tokens)
    while tokens and PRECEDENCE.get(tokens[0].upper(), 0) > min_precedence:
        symbol = tokens.pop(0).upper()
        right = _parse(tokens, PRECEDENCE[symbol])
        if symbol in CompareExpr.OPERATORS:
            left = CompareExpr(symbol, left, right)
        else:
            left = BINARY[symbol](left, right)
    return left


def _operand(tokens: list[str]) -> Expr:
    if not tokens:
        raise ParseError("Unexpected end of expression")
    token = tokens.pop(0)

    if token == "(":
        expr = _parse(tokens, 0)
        if not tokens or tokens.pop(0) != ")":
            raise ParseError("Missing ')'")
        return expr
    if token.upper() == "NOT":
        return NotExpr(_parse(tokens, NOT_PRECEDENCE))
    if token == "-" and tokens and (number := parse_number(tokens[0])) is not None:
        tokens.pop(0)
        return NumberLiteral(-number)
    if token in BOOLEANS:
        return BoolLiteral(BOOLEANS[token])

    number = parse_number(token)
    if number is not None:
        return NumberLiteral(number)
    if token.isidentifier() and token.upper() not in PRECEDENCE:
        return VariableExpr(token)
    raise ParseError(f"Unexpected token '{token}'")

import operator
from typing import ClassVar

from ..context import Context, Value
from ..errors import ParseError, TypeMismatchError
from .base import BinaryExpr, Expr, ValueType, require_bool, require_number


class CompareExpr(BinaryExpr):
    OPERATORS: ClassVar = {
        "==": operator.eq,
        "!=": operator.ne,
        "<": operator.lt,
        "<=": operator.le,
        ">": operator.gt,
        ">=": operator.ge,
    }

    def __init__(self, symbol: str, left: Expr, right: Expr) -> None:
        if symbol not in self.OPERATORS:
            raise ParseError(f"Unknown comparison operator '{symbol}'")
        super().__init__(left, right)
        self.symbol = symbol

    def _evaluate(self, context: Context) -> Value:
        left = require_number(self._left.evaluate(context), self.symbol)
        right = require_number(self._right.evaluate(context), self.symbol)
        return self.OPERATORS[self.symbol](left, right)

    def validate(self) -> ValueType:
        for child in (self._left, self._right):
            if child.validate() is ValueType.BOOL:
                raise TypeMismatchError(
                    f"'{self.symbol}' expects numbers, got a boolean"
                )
        return ValueType.BOOL

    def computed_value(self, context: Context) -> Value | None:
        return self._left.computed_value(context)


class LogicalExpr(BinaryExpr):
    def validate(self) -> ValueType:
        for child in (self._left, self._right):
            if child.validate() is ValueType.NUMBER:
                raise TypeMismatchError(
                    f"'{self.symbol}' expects booleans, got a number"
                )
        return ValueType.BOOL


class AndExpr(LogicalExpr):
    symbol = "AND"

    def _evaluate(self, context: Context) -> Value:
        return require_bool(self._left.evaluate(context), self.symbol) and require_bool(
            self._right.evaluate(context), self.symbol
        )


class OrExpr(LogicalExpr):
    symbol = "OR"

    def _evaluate(self, context: Context) -> Value:
        return require_bool(self._left.evaluate(context), self.symbol) or require_bool(
            self._right.evaluate(context), self.symbol
        )


class NotExpr(Expr):
    def __init__(self, child: Expr) -> None:
        self._child = child

    def children(self) -> tuple[Expr, ...]:
        return (self._child,)

    def _evaluate(self, context: Context) -> Value:
        return not require_bool(self._child.evaluate(context), "NOT")

    def validate(self) -> ValueType:
        if self._child.validate() is ValueType.NUMBER:
            raise TypeMismatchError("'NOT' expects a boolean, got a number")
        return ValueType.BOOL

    def to_string(self) -> str:
        return f"(NOT {self._child.to_string()})"

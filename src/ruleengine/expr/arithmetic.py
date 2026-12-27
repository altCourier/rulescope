from abc import abstractmethod

from ..context import Context, Value
from ..errors import DivisionByZeroError, TypeMismatchError
from .base import BinaryExpr, ValueType, require_number


class ArithmeticExpr(BinaryExpr):
    def _evaluate(self, context: Context) -> Value:
        left = require_number(self._left.evaluate(context), self.symbol)
        right = require_number(self._right.evaluate(context), self.symbol)
        return self._apply(left, right)

    @abstractmethod
    def _apply(self, left: float, right: float) -> int | float: ...

    def validate(self) -> ValueType:
        for child in (self._left, self._right):
            if child.validate() is ValueType.BOOL:
                raise TypeMismatchError(
                    f"'{self.symbol}' expects numbers, got a boolean"
                )
        return ValueType.NUMBER

    def computed_value(self, context: Context) -> Value | None:
        return self.evaluate(context)


class AddExpr(ArithmeticExpr):
    symbol = "+"

    def _apply(self, left, right):
        return left + right


class SubExpr(ArithmeticExpr):
    symbol = "-"

    def _apply(self, left, right):
        return left - right


class MulExpr(ArithmeticExpr):
    symbol = "*"

    def _apply(self, left, right):
        return left * right


class DivExpr(ArithmeticExpr):
    symbol = "/"

    def _apply(self, left, right):
        if right == 0:
            raise DivisionByZeroError()
        return left / right

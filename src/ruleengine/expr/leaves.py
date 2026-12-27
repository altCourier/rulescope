from ..context import Context, Value
from .base import Expr, ValueType


class NumberLiteral(Expr):
    def __init__(self, value: int | float) -> None:
        self._value = value

    def _evaluate(self, context: Context) -> Value:
        return self._value

    def validate(self) -> ValueType:
        return ValueType.NUMBER

    def to_string(self) -> str:
        return str(self._value)


class BoolLiteral(Expr):
    def __init__(self, value: bool) -> None:
        self._value = value

    def _evaluate(self, context: Context) -> Value:
        return self._value

    def validate(self) -> ValueType:
        return ValueType.BOOL

    def to_string(self) -> str:
        return "true" if self._value else "false"


class VariableExpr(Expr):
    def __init__(self, name: str) -> None:
        self._name = name

    def _evaluate(self, context: Context) -> Value:
        return context.get(self._name)

    def validate(self) -> ValueType:
        return ValueType.UNKNOWN

    def to_string(self) -> str:
        return self._name

from abc import ABC, abstractmethod
from enum import Enum

from ..context import Context, Value
from ..errors import RuleEngineError, TypeMismatchError


class ValueType(Enum):
    NUMBER = "number"
    BOOL = "boolean"
    UNKNOWN = "unknown"  # variables, until runtime


class Expr(ABC):
    def evaluate(self, context: Context) -> Value:
        try:
            value = self._evaluate(context)
        except RuleEngineError:
            context.record(self, "ERROR")
            raise
        context.record(self, value)
        return value

    def children(self) -> tuple["Expr", ...]:
        return ()

    @abstractmethod
    def _evaluate(self, context: Context) -> Value: ...

    @abstractmethod
    def validate(self) -> ValueType: ...

    @abstractmethod
    def to_string(self) -> str: ...

    def computed_value(self, context: Context) -> Value | None:
        """Number to show next to a rule's result, if any."""
        return None


class BinaryExpr(Expr):
    symbol: str

    def __init__(self, left: Expr, right: Expr) -> None:
        self._left = left
        self._right = right

    def children(self) -> tuple[Expr, ...]:
        return (self._left, self._right)

    def to_string(self) -> str:
        return f"({self._left.to_string()} {self.symbol} {self._right.to_string()})"


def require_number(value: Value, symbol: str) -> int | float:
    if isinstance(value, bool):
        raise TypeMismatchError(f"'{symbol}' expects numbers, got a boolean")
    return value


def require_bool(value: Value, symbol: str) -> bool:
    if not isinstance(value, bool):
        raise TypeMismatchError(f"'{symbol}' expects booleans, got a number")
    return value

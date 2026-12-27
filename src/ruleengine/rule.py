from dataclasses import dataclass

from .context import Context, Value
from .errors import DivisionByZeroError, RuleEngineError, TypeMismatchError
from .expr.base import Expr, ValueType, require_bool


@dataclass
class RuleResult:
    name: str
    passed: bool = False
    computed: Value | None = None
    error: str | None = None


class Rule:
    def __init__(self, name: str, expr: Expr, action: str | None = None) -> None:
        if expr.validate() is ValueType.NUMBER:
            raise TypeMismatchError("A rule must produce a boolean")
        self.name = name
        self.expr = expr
        self.action = action or name

    def evaluate(self, context: Context) -> RuleResult:
        try:
            passed = require_bool(self.expr.evaluate(context), self.name)
            computed = self.expr.computed_value(context)
        except DivisionByZeroError as error:
            message = f"{error} in expression {self.expr.to_string()}"
            return RuleResult(self.name, error=message)
        except RuleEngineError as error:
            return RuleResult(self.name, error=str(error))
        return RuleResult(self.name, passed, computed)

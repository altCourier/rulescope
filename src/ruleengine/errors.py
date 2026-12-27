class RuleEngineError(Exception):
    """Base class for every error the engine reports."""


class UndefinedVariableError(RuleEngineError):
    def __init__(self, name: str) -> None:
        super().__init__(f"Undefined variable '{name}'")
        self.name = name


class DivisionByZeroError(RuleEngineError):
    def __init__(self) -> None:
        super().__init__("Division by zero")


class TypeMismatchError(RuleEngineError):
    """An operator received a value of the wrong type."""


class ParseError(RuleEngineError):
    """A rule or record line is malformed."""

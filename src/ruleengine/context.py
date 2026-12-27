from .errors import UndefinedVariableError

Value = int | float | bool


class Context:
    """Variable bindings for a single record."""

    def __init__(self) -> None:
        self._values: dict[str, Value] = {}

    def set(self, name: str, value: Value) -> None:
        self._values[name] = value

    def get(self, name: str) -> Value:
        try:
            return self._values[name]
        except KeyError:
            raise UndefinedVariableError(name) from None

    def has(self, name: str) -> bool:
        return name in self._values

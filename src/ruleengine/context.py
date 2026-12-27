from .errors import UndefinedVariableError

Value = int | float | bool


class Context:
    """Variable bindings for a single record."""

    def __init__(self) -> None:
        self._values: dict[str, Value] = {}
        self._trace: dict[object, object] | None = None

    def start_trace(self) -> dict[object, object]:
        self._trace = {}
        return self._trace

    def record(self, node: object, outcome: object) -> None:
        if self._trace is not None:
            self._trace[node] = outcome

    def set(self, name: str, value: Value) -> None:
        self._values[name] = value

    def get(self, name: str) -> Value:
        try:
            return self._values[name]
        except KeyError:
            raise UndefinedVariableError(name) from None

    def has(self, name: str) -> bool:
        return name in self._values

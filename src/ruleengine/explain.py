from collections.abc import Iterator

from .expr.base import Expr


def explain(expr: Expr, trace: dict, depth: int = 1) -> Iterator[str]:
    outcome = trace.get(expr, "not evaluated")
    if isinstance(outcome, bool):
        outcome = "TRUE" if outcome else "FALSE"
    elif isinstance(outcome, float):
        outcome = round(outcome, 10)
    yield f"{'  ' * depth}{expr.to_string()}  => {outcome}"
    if expr in trace:
        for child in expr.children():
            yield from explain(child, trace, depth + 1)

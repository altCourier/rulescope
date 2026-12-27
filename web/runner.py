"""Glue between the web page and the rule engine."""

import contextlib
import io
from pathlib import Path

from ruleengine.__main__ import run
from ruleengine.loader import load_file


def evaluate(source: str, show_trace: bool) -> str:
    Path("input.txt").write_text(source, encoding="utf-8")
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        run(load_file("input.txt"), show_trace)
    return output.getvalue()

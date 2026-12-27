from collections.abc import Iterator
from dataclasses import dataclass, field

from .context import Context, Value
from .errors import ParseError, RuleEngineError
from .infix import parse_infix
from .parser import BOOLEANS, parse_expression, parse_number
from .rule import Rule


@dataclass
class LoadedData:
    rules: list[Rule] = field(default_factory=list)
    records: list[tuple[str, Context]] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)


def load_file(path: str) -> LoadedData:
    with open(path, encoding="utf-8-sig") as file:
        text = file.read()

    data = LoadedData()
    section = None
    for number, line in _logical_lines(text):
        try:
            if line in ("[RULES]", "[INFIX_RULES]", "[RECORDS]"):
                section = line
            elif section == "[RULES]":
                data.rules.append(_parse_rule(line, parse_expression))
            elif section == "[INFIX_RULES]":
                data.rules.append(_parse_rule(line, parse_infix))
            elif section == "[RECORDS]":
                data.records.append(_parse_record(line))
            else:
                raise ParseError("Line is outside [RULES] and [RECORDS]")
        except RuleEngineError as error:
            data.errors.append(f"Line {number}: {error}")
    return data


def _logical_lines(text: str) -> Iterator[tuple[int, str]]:
    """Skip comments and join lines that wrap after a comma."""
    pending = None
    for number, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if pending and ("|" in line or line.startswith("[")):
            yield pending
            pending = None
        if pending:
            number, line = pending[0], f"{pending[1]} {line}"
        if line.endswith(","):
            pending = (number, line)
        else:
            yield number, line
            pending = None
    if pending:
        yield pending


def _split_line(line: str) -> tuple[str, str]:
    name, separator, body = line.partition("|")
    if not separator or not name.strip() or not body.strip():
        raise ParseError("Expected 'NAME | content'")
    return name.strip(), body.strip()


def _parse_rule(line: str, parse) -> Rule:
    name, body = _split_line(line)
    return Rule(name, parse(body))


def _parse_record(line: str) -> tuple[str, Context]:
    record_id, body = _split_line(line)
    context = Context()
    for pair in body.split(","):
        key, separator, raw = pair.partition("=")
        key, raw = key.strip(), raw.strip()
        if not separator or not key.isidentifier() or context.has(key):
            raise ParseError(f"Bad or duplicate entry '{pair.strip()}'")
        context.set(key, _parse_value(raw))
    return record_id, context


def _parse_value(raw: str) -> Value:
    if raw in BOOLEANS:
        return BOOLEANS[raw]
    number = parse_number(raw)
    if number is None:
        raise ParseError(f"Invalid value '{raw}'")
    return number

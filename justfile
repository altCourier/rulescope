set windows-shell := ["cmd.exe", "/c"]

default:
    @just --list

run file="examples/input.txt":
    uv run python -m ruleengine {{file}}

test:
    uv run pytest

lint:
    uv run ruff check .
    uv run ruff format --check .

fmt:
    uv run ruff format .

check: lint test

uml:
    uv run python scripts/make_uml.py

explain file="examples/input.txt":
    uv run python -m ruleengine {{file}} --explain

web:
    uv run python scripts/build_site.py
    uv run python -m http.server -d _site
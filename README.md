# Rule Engine

An object-oriented expression and rule evaluator in Python (COM2043, Project 2).

## Requirements
Python 3.10+, [uv](https://docs.astral.sh/uv/) and [just](https://github.com/casey/just)

## Setup
You need [uv](https://docs.astral.sh/uv/) and [just](https://github.com/casey/just). uv downloads a suitable Python if you don't have one.

Windows:
```
winget install --id astral-sh.uv -e
winget install --id Casey.Just -e
```

macOS (with [Homebrew](https://brew.sh)):
```
brew install uv just
```

Then **open a new terminal**, go to the project folder and run:
```
just run
```
The first run creates the environment automatically.

## Usage
```
just run                       # evaluates examples/input.txt
just run examples/nested.txt   # nesting and short-circuiting
just run examples/errors.txt   # type, runtime and input errors
just test
```

## Design
- Every expression is an `Expr` object with `evaluate`, `validate` and `to_string`.
- `AND` and `OR` short-circuit.
- `Rule` catches errors, so one failure never stops the run.
- Bad input lines are reported with their line number and skipped.

# RuleScope

[![CI](https://github.com/altCourier/rulescope/actions/workflows/ci.yml/badge.svg)](https://github.com/altCourier/rulescope/actions/workflows/ci.yml)
[![Pages](https://github.com/altCourier/rulescope/actions/workflows/pages.yml/badge.svg)](https://github.com/altCourier/rulescope/actions/workflows/pages.yml)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)

A Python rule engine that shows how every decision was reached.

## [▶ Try it in your browser](https://altcourier.github.io/rulescope/)

Write your own rules and records, press **Run** and follow the evaluation. No installation needed.

## Demo
`just explain` shows how each result was reached, including branches skipped by short-circuiting:

```
SCHOLARSHIP -> FALSE
  ((gpa >= 3.5) AND (credits >= 60))  => FALSE
    (gpa >= 3.5)  => FALSE
      gpa  => 3.45
      3.5  => 3.5
    (credits >= 60)  => not evaluated
```

## Features
- Prefix and infix rule syntax
- Explain mode
- Short-circuit `AND` / `OR`
- Clear errors for undefined variables, division by zero, type mismatches and bad input lines
- Interactive web playground

## Setup
Install [uv](https://docs.astral.sh/uv/) and [just](https://github.com/casey/just).

```
winget install --id astral-sh.uv -e     # Windows
winget install --id Casey.Just -e

brew install uv just                    # macOS
```

Then open a new terminal in the project folder.

## Usage
```
just run                        # sample rules
just run examples/infix.txt     # infix syntax
just run examples/nested.txt    # short-circuiting
just run examples/errors.txt    # error handling
just explain                    # evaluation trace
just test
just web                        # playground at http://localhost:8000
```

## Rule syntax
```
[RULES]
SCHOLARSHIP | AND ( >= gpa 3.50 ) ( >= credits 60 )

[INFIX_RULES]
BONUS_PASS | midterm * 0.4 + final * 0.6 >= 70

[RECORDS]
STU-01 | gpa=3.65, credits=72, midterm=80, final=85
```

## How it works
```mermaid
flowchart LR
    A[Input file] --> B[Loader]
    B --> C[Prefix or infix parser]
    C --> D[Expr tree]
    B --> E[Context per record]
    D --> F[Rule]
    E --> F
    F --> G[Result and trace]
```

See the [class diagram](docs/uml.md), which is regenerated automatically.

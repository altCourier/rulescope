import argparse
import sys

from .loader import LoadedData, load_file
from .rule import RuleResult


def format_result(result: RuleResult, width: int) -> str:
    name = result.name.ljust(width)
    if result.error:
        return f"{name} -> ERROR: {result.error}"
    status = "TRUE" if result.passed else "FALSE"
    if result.computed is None:
        return f"{name} -> {status}"
    return f"{name} -> {status.ljust(5)} (Computed: {result.computed:.2f})"


def run(data: LoadedData) -> None:
    width = max((len(rule.name) for rule in data.rules), default=0)

    print("=== OBJECT-ORIENTED RULE EVALUATION ENGINE ===")
    print(f"Loaded {len(data.rules)} Rules:")
    for rule in data.rules:
        print(f" - {rule.name.ljust(width)} : {rule.expr.to_string()}")
    for error in data.errors:
        print(f"WARNING: {error}")

    passed = failed = errors = 0
    print("\n--- EVALUATING RECORDS ---")
    for record_id, context in data.records:
        print(f"\n[RECORD {record_id}]")
        for rule in data.rules:
            result = rule.evaluate(context)
            print(format_result(result, width))
            if result.error:
                errors += 1
            elif result.passed:
                passed += 1
            else:
                failed += 1

    print("\n=== SUMMARY ===")
    print(f"Records Evaluated : {len(data.records)}")
    print(
        f"Total Rule Checks : {passed + failed + errors} "
        f"(Passed: {passed}, Failed: {failed}, Errors: {errors})"
    )


def main() -> int:
    parser = argparse.ArgumentParser(prog="ruleengine")
    parser.add_argument("file", help="input file with [RULES] and [RECORDS]")
    args = parser.parse_args()

    try:
        data = load_file(args.file)
    except (OSError, UnicodeDecodeError) as error:
        print(f"ERROR: Cannot read '{args.file}': {error}", file=sys.stderr)
        return 1

    run(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())

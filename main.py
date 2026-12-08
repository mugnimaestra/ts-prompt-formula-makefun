import os

PROMPT = """Act as a senior TypeScript engineer. Ship a clean, zero-bug app in one pass; no TODOs or stubs.

Inputs:
- Scope: [GOAL_TYPES_CRITERIA]
- Stack: [RUNTIME_FRAMEWORK]
- Gates: [tsc --noEmit; lint; test; build; smoke]
- Variant: [API: validate I/O, HTTP codes | UI: loading/empty/error, accessibility | CLI: exit codes, --help]

Non-negotiable:
- Types: strict, noUncheckedIndexedAccess, exactOptionalPropertyTypes; no any, unsafe as, !, @ts-ignore/@ts-expect-error, eslint-disable.
- Errors: parse unknown boundary inputs; typed Result/error unions, exhaustive never checks, no silent catches or unhandled rejections.
- Tests & gate: unit, edge, and failure tests (0 skipped); clean build and lint (0 errors, 0 warnings).

Verify & proof:
1. Define types, implement modules, write tests, run all Gates.
2. On any error/warning, fix root cause (never weaken types/lint/tests) and loop all Gates until clean.
3. Ship only with proof: files, Gate commands (exit 0), test counts, smoke output."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PROMPT)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()

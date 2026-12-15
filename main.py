"""Entry for make.fun: Name a Tiny Holiday for Today."""

import os

ENTRY = (
    "National Almost Day: celebrate one thing you nearly finished, "
    "then give it ten honest minutes and a snack."
)


def validate(entry: str) -> str:
    assert 1 <= len(entry) <= 140
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

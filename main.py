import os
from pathlib import Path

# The Moon's one-line review: tides pulled for four billion years,
# a slow recession of 3.8 centimetres a year, and one dry verdict.
ENTRY = (
    "After four billion years of pulling your tides, I'm leaving at "
    "3.8 centimetres a year \u2014 and you still call it a phase."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

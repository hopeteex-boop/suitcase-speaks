"""The suitcase speaks.

One line, first person, 135 characters: three weeks unopened by the door,
and the snow globe that was supposed to be small. Writes the line to
/output/entry.txt for make.fun's one-line bounty "One Line From Your
Suitcase After the Trip". Outside the grader, MAKEFUN_OUTPUT_DIR stands
in for /output.
"""

import os

LINE = (
    "Three weeks unopened by the door, and I'm still the only one who "
    "carried everything — including the snow globe you swore was 'small.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, cap is 160"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

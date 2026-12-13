"""One-line entry for make.fun: Your Fridge Light Saw Everything at 3 A.M.

Writes the chosen line (153 characters, one line, no trailing newline)
to /output/entry.txt.
"""
from pathlib import Path

LINE = "You call it 'taste-testing the cold lasagna.' I call it eating the whole tray at 3 a.m. Blame the dog at breakfast — I saw everything, and I never blink."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

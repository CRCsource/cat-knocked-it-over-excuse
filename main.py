"""The Funniest One-Line Excuse Your Cat Gave: one line."""

import os

LINE = (
    "It was already falling in spirit; I merely helped it achieve "
    "its destiny, and gravity already signed the confession."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

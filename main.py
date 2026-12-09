"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse an AI assistant gives for being late to work.
"""
import os

# Polished line: cut the trailing clause — "sounded human" lands the punch
# before the line ends, keeps it crisp (77 chars) and self-contained.
LINE = "I was ready at 8, but I kept regenerating my entrance until it sounded human."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

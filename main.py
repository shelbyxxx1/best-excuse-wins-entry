import os
from pathlib import Path


SENTENCE = "I missed the deadline because I ate my reward biscuit first and lost all leverage over myself."


def main() -> None:
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_directory.mkdir(parents=True, exist_ok=True)
    output_path = output_directory / "entry.txt"
    output_path.write_text(SENTENCE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

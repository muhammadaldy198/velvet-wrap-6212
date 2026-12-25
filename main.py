import os
from pathlib import Path

LINE = (
    "Toast soft sesame bun; sear 45g thin beef 90s salt-pepper, "
    "top American cheese, 2 pickles, diced onion, ketchup, "
    "mustard; wrap 60s steam-melt, bite molten."
)


def main():
    # Deterministic single line, exactly as the judge reads it.
    if not 1 <= len(LINE) <= 160:
        raise ValueError("entry line must contain 1 to 160 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

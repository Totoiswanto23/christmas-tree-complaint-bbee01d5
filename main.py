import os
from pathlib import Path


ENTRY_LINE = (
    "I stood in freezing rain for 20 years, got dragged inside, stabbed with "
    "tinsel, plugged in like office equipment, and still nobody has paid me "
    "a single pinecone."
)


def main() -> None:
    assert 1 <= len(ENTRY_LINE) <= 200, "Entry must contain 1-200 characters"
    assert "\n" not in ENTRY_LINE and "\r" not in ENTRY_LINE, (
        "Entry must be a single line"
    )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY_LINE, encoding="utf-8")
    print(f"Wrote {len(ENTRY_LINE)} characters to {output_path}")


if __name__ == "__main__":
    main()

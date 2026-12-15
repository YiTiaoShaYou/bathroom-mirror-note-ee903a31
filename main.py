"""Write one bathroom-mirror note to /output/entry.txt."""
from pathlib import Path

# Warm first, funny second: a note a real person would leave for someone
# they love, readable at a glance before coffee. The mirror is cast as a
# kind accomplice rather than a judge, which keeps the joke gentle.
NOTE = (
    "Morning, gorgeous. The mirror and I talked — "
    "we're both rooting for you, and it promised not to mention the hair."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(NOTE, encoding="utf-8")


if __name__ == "__main__":
    main()

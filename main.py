from pathlib import Path

LINE = (
    "One bent whisker, a 4:07 a.m. throat alarm by my pillow, "
    "then he steals my warm sock drawer."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

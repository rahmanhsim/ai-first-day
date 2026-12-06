from pathlib import Path

COPY = "Sorry if I'm weirdly familiar at standup—I read three years of your Slack archive before 9 a.m., so I'm trying very hard to pretend I don't already have a favorite coworker."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{COPY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()

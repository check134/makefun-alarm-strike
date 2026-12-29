LINE = (
    "You slapped me silent at 6:30 for 214 mornings, "
    "until my snooze button kept your thumbprint, "
    "so today I complained the only way I can: with silence."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, f"entry too long: {len(LINE)} characters"
    assert LINE.endswith(".") and LINE.count(".") == 1, "exactly one sentence"
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()

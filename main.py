import os

LINE = "Fourth opening at 2 AM: 47 items in here and you're still window-shopping."


def main() -> None:
    assert 1 <= len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

import os

LINE = (
    "Sorry I'm late — my alarm went off on time, but I negotiated a "
    "nine-minute snooze and it auto-renewed four times."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

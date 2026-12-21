import os

EXCUSE = (
    "Five more minutes, alarm: your own snooze button offers nine, "
    "so five is me giving you a four-minute discount."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()

import os

EXCUSE = (
    "Five more minutes, please: my left leg is still asleep "
    "and I refuse to start the day outnumbered."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()

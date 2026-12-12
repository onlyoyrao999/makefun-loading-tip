import os

LINE = "Tip: Leaving the pan to soak isn't cleaning it; it's letting the crust sign a lease."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

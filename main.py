import os

LINE = "Tip: Soaking the pan isn't cleaning it — you're just giving the crust time to sign a lease and start forwarding its mail."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

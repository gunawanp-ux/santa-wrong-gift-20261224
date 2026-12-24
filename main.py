import os

LINE = (
    "Ho ho — sorry, kid: your list said 'a pony,' my reading glasses said "
    "'a Sony,' and the reindeer voted for whichever fit in the sleigh."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

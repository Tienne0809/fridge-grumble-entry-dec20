"""What the Fridge Grumbles at 2 AM — one line, the fridge's own voice."""

LINE = (
    "2 AM. You open me, stare at Tuesday's leftovers, close me, "
    "then reopen me like I restocked out of spite. I didn't."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        raise
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()

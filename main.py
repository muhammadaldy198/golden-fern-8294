import os

RULE = (
    "Please collect lunch at the beep, dear colleague: left inside, your "
    "soup is the unexpected item and the queue waits for assistance."
)


def main():
    # Challenger class: soup is the unexpected item, 131 characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()

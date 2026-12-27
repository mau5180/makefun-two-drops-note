"""Two Drops Left: The Passive-Aggressive Coffee Machine Note - entry.

Prints the entry (139 characters).
"""

ENTRY = 'To whoever left two drops: thank you for the generous tasting sample. The rest of us will now hold a small ceremony and brew an actual pot.'


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

import os

RULE = (
    "Please cover your dish, lovely colleague: uncovered, the turntable "
    "DJs your marinara across the ceiling for the next lunch's encore."
)


def main():
    # Challenger class: turntable DJ splattering marinara, 132 characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()

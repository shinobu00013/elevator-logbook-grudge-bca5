"""Print one elevator excuse and write it to /output/entry.txt."""

import os

LINE = (
    "I stopped between floors because my logbook says 'cable sway, ignore' "
    "in pencil, while my twin got new rollers; let the favorite earn that "
    "inspection sticker."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

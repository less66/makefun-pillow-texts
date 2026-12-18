"""Entry for the make.fun bounty 'Your Pillow Texts You at Midnight'."""

import os

# The pillow has heard it all, every single night.
LINE = (
    "I've heard every 3 a.m. thought you have, and honestly "
    "the ceiling isn't impressed either."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

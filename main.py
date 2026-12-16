import os

ENTRY = (
    "In 2024 I wrote 'TODO: ask Dana'; Dana quit in 2025, her replacement "
    "quit in 2026, so now I brief the TODO every Monday at 9:04 like it's "
    "my manager."
)


def main():
    # Write the one-line entry exactly as authored, with no trailing newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

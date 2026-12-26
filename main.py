"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself putting my gym shoes by the door means I'll go, "
    "then at 6:30 I step over them in slippers to make tea like "
    "they're a tiny toll booth."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

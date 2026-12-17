"""Self-incriminating bug line: a resignation test-send that was not a test."""

import os

ENTRY = (
    "Email app sent my resignation to my boss instead of saving it, "
    "right after I hit send just to see how it would feel"
)


def main() -> None:
    # The gate reads /output/entry.txt as UTF-8, 1-200 characters, one line.
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

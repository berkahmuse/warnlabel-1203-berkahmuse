"""Write the warning-label entry to /output/entry.txt."""

import os

ENTRY = (
    "FRAGILE: do not stack anything else on top; contents are already "
    "carrying everything alone and one dropped spoon away from crying "
    "in the shower."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180 or len(ENTRY.split()) > 25:
        raise ValueError("label breaks the 180-char / 25-word gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != ENTRY + "\n":
            raise RuntimeError("entry.txt readback mismatch")


if __name__ == "__main__":
    main()

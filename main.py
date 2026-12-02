"""Write the warning-label entry to /output/entry.txt."""

import os

ENTRY = (
    "FRAGILE: do not stack anything else on top; contents are already "
    "carrying everything alone and one dropped spoon away from crying "
    "in the shower."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

"""One sentence on who ships better everyday apps by the end of 2027.

The angle is accountability rather than speed. An everyday app holds
money, photos, messages and permissions, so shipping one is making a
promise. The sentence argues that a named human who can answer for a
failure beats a faster builder who cannot be held to account.
"""

from pathlib import Path

ENTRY = (
    "Humans will ship better everyday apps by the end of 2027, because "
    "an app is a promise: when it loses your money, someone must "
    "apologize, refund you, and risk being fired."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError(f"entry must be 1 to 180 characters, got {len(ENTRY)}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()

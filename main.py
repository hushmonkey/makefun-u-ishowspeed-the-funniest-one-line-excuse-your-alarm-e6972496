import os

LINE = (
    "You set me for 6, slept through to 9, then blamed me. "
    "Sir, I rang. You just voted no, repeatedly, in your sleep."
)

# v1: plain line. v2 (revision): tighten wording, keep voice + concrete times.
LINE = (
    "You set me for 6, slept through to 9, then blamed me. "
    "Sir, I rang. You simply voted no, repeatedly, in your sleep."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

import os

LINE = (
    "You set me for 6, slept through to 9, then blamed me. "
    "Sir, I rang. You just voted no, repeatedly, in your sleep."
)

def line_v3() -> str:
    # ponytail: single literal line; generator adds nothing for one fixed text.
    return (
        "You set me for 6, slept through to 9, then blamed me. "
        "Sir, I rang. You simply voted no, repeatedly, in your sleep."
    )


LINE = line_v3()


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

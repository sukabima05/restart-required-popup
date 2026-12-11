import os

LINE = (
    "Restart required: we've been ready since Tuesday. We waited until you "
    "shared your screen for the quarterly review, so all 12 attendees could "
    "watch your 40 unsaved tabs die together."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts only UTF-8 text of 1-199
    # characters that is not only white space. Fail loudly here rather
    # than ship an invalid entry if the line is ever edited past the cap.
    assert LINE.strip(), "entry line must not be blank"
    assert len(LINE) <= 199, f"entry line is {len(LINE)} chars, gate cap is 199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

"""One Line, One Whole Story: write a single-line tiny story to /output/entry.txt."""

import os

STORY = (
    "Mina pawned her mother's ring to keep the loan sharks from her "
    "brother's door, then hated his silence for ten years\u2014until his "
    "will left her the house he'd spent them quietly buying in her name."
)


def main() -> None:
    # Self-check against the published gate before writing anything:
    # one line of UTF-8 text, 1 to 240 characters, not only white space.
    assert "\n" not in STORY and STORY.strip() == STORY
    assert 1 <= len(STORY) <= 240, len(STORY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(STORY + "\n")


if __name__ == "__main__":
    main()

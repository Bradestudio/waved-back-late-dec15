"""One-line late excuse: the wrong wave that became a 12-minute friendship.

The inversion: nothing blocked the narrator. Politeness did. One mistaken
wave at a stranger escalates into twelve committed minutes of being his
friend, because confessing the mistake felt ruder than arriving late.
"""

import os

LINE = (
    "Sorry I'm late — I waved back at a man who wasn't waving at me, "
    "then spent 12 minutes being his friend because admitting it felt "
    "ruder than being late."
)


def self_check() -> None:
    # Gate: UTF-8 text, 1-200 characters, not only whitespace, one line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    assert len(LINE) == 151  # 49 characters of headroom under the cap


def main() -> None:
    self_check()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

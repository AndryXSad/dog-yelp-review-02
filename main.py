"""One-line Yelp review of living with my human, written by the dog.

Design: the review opens with the star rating and the verdict a Yelp
reviewer would give ("would live here again"), then stacks two exact
household details that prove the dog actually lives there -- the human
apologizing for stepping on a paw, dinner landing at six sharp -- and
closes on the one complaint: the human still believes a cheese wrapper
can be opened quietly in another room. Rating first, joke early, one
household, dog's voice end to end, well under the 199-character cap.
"""

import os

REVIEW = (
    "★★★★☆ Would live here again: the tall one apologizes for stepping "
    "on my paw, dinner lands at six sharp, yet he still pretends I can't "
    "hear a cheese wrapper from three rooms away, every time."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    main()

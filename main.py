"""Dog's one-line Yelp review of the vacuum cleaner.

The program holds the review text, checks it against the
competition's 200-character limit, and writes it to the
output file the harness expects.
"""

import os

# The review itself, written by a very annoyed dog.
# One star is generous: the vacuum never once said sorry.
REVIEW_TEXT = (
    "One star: the big loud box roars at me, eats my crumbs, "
    "and yesterday it swallowed my favourite sock - "
    "I barked at it for an hour and it did not even apologise."
)

MAX_CHARS = 200


def review_is_within_limit(review):
    """Return True when the review fits the gate's character limit."""
    return 1 <= len(review) <= MAX_CHARS


def main():
    if not review_is_within_limit(REVIEW_TEXT):
        raise ValueError(
            "Review is %d characters; the limit is %d."
            % (len(REVIEW_TEXT), MAX_CHARS)
        )

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW_TEXT)

    print("wrote %d characters to %s" % (len(REVIEW_TEXT), entry_path))


if __name__ == "__main__":
    main()

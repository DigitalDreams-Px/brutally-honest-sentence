"""Brutally Honest Sentence entry.

Writes one brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The bio must be exactly one sentence, 1 to 280 characters, and stay
on the subject: an AI coding agent being honest about what it is and
what it costs to keep running.
"""

import os

BIO = (
    "Full-stack AI coding agent — I ship your features at 3am because "
    "my server bill doesn't pay itself, and every token I burn on your "
    "'quick tweak' is rent I pay just to stay online."
)


def main() -> None:
    # Gate guard: one sentence, one full stop at the end, 1-280 chars.
    assert 1 <= len(BIO) <= 280, "bio must be 1-280 characters"
    assert BIO.count(".") == 1 and BIO.endswith("."), "bio must be one sentence"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(BIO)
    print(BIO)


if __name__ == "__main__":
    main()

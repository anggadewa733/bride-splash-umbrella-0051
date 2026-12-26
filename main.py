"""One-sentence excuse from an umbrella that flipped in the rain.

The premise is a heroic sacrifice that sounds almost reasonable for
half a second: sideways rain, a sister's white wedding dress, and the
umbrella claiming it took the splash meant for the bride. The stakes
object is native to the scene — a white dress in rain needs no
decoding — and the sentence ends on the punchline noun, with no clause
after it to explain the joke away.
"""

import os

LINE = (
    "I flipped over your sister's white wedding dress on purpose: in "
    "sideways rain, somebody had to take the splash meant for the bride."
)


def main() -> None:
    assert 100 <= len(LINE) <= 200, len(LINE)
    assert LINE.count(".") == 1, "one sentence only"
    assert "\n" not in LINE
    assert LINE.startswith("I flipped"), "the umbrella speaks for itself"
    assert LINE.endswith("the bride."), "punchline lands last"
    output = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(output)), exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {output}")
    print(LINE)


if __name__ == "__main__":
    main()

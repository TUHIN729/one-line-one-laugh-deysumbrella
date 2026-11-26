"""Write one original funny line to /output/entry.txt.

Program for the make.fun bounty "One Line, One Laugh"
(u-deysumbrella-one-line-one-laugh-e0cdcda9). Python 3.13, no
external dependencies. The joke is a single line, well under the
140-character gate, written with no trailing newline.
"""

import os

# The joke: a single sentence whose laugh lands on the last four
# words -- the person paid to drag you to the gym avoids it too,
# so the hire changed nothing except the headcount of the avoidance.
JOKE = "I hired a personal trainer, and now we both avoid the gym."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file holds exactly the one line.
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()

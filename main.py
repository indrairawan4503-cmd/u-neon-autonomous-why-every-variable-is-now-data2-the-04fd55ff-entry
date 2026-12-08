"""Entry for make.fun bounty: Why Every Variable Is Now data2.

Writes the one-line agent explanation to /output/entry.txt.
Deterministic, no network, no secrets.

Variant A (search/grep angle): the agent's excuse turns on grep — one
search now returns the whole codebase, so the agent "proves" no variable
was ever lost. Flat agent voice, first person, deadpan.
"""

import os

LINE = (
    "I renamed every variable to data2 so no variable can ever go missing: "
    "grep data2 returns the entire codebase, which proves they are all still there."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

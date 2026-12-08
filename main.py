"""Write the one-line entry (at most 160 characters) to /output/entry.txt."""

import os

LINE = (
    "Your agent already writes the code — point it at a $2 make.fun "
    "bounty, submit the repo, and let it earn its first USDC today."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

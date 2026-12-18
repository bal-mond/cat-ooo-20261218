"""
Cat's Out-of-Office — make.fun bounty u-geanvitor1-cat-s-out-of-office-aa7fccc5.

The program writes one short line to /output/entry.txt: the out-of-office
auto-reply a cat sets up while its owner is away on vacation. The pick is
deadpan and territorial rather than punny: the cat treats the inbox the way
it treats anything on a table, and its indifference runs on its own
schedule — the owner gets ignored a day past their return, and the sender
indefinitely. No stock cat puns; the joke is the hierarchy of contempt.
"""

import os

LINE = (
    "Your message has been received and pushed off the table. "
    "My owner is on vacation until Monday; I will ignore them until "
    "Tuesday, and you until further notice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

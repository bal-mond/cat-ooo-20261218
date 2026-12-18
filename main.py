"""Cat's Out-of-Office: one-line entry.

Pick: deadpan cat-logic -- an email is an object on a surface,
so it gets pushed off; the owner's return is noted, then punished
with a day of ignoring, which is the real feline calendar.
"""

import os

LINE = (
    "Your message has been received and pushed off the table. "
    "My owner is on vacation until Monday; I will ignore them "
    "until Tuesday, and you until further notice."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One funny line: the resolution already broken, and how.

New year, same person: the gym resolution survived until
the building's lift broke, which felt like the universe
personally cancelling leg day and ordering pizza.
"""

import os

LIMIT = 160
LINE = ("My resolution was daily exercise; it died on Jan 2 "
        "when the lift broke, I took it as a sign, and "
        "celebrated surviving the stairs with pizza.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Second revision Dec 24: ran locally, resolution line
# inside the cap; output verified.
# Revision pass Dec 24: broken lift plus pizza is the how;
# line kept exactly as written.

#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production

An entry for the make.fun competition
"The Excuse You Blurt Out After Wiping Production"
(u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae).

Running this program prints the excuse blurted out in the first
ten seconds after wiping production. It is never an outright lie —
it is a lawyerly reframe produced at panic speed. This one concedes
the worse fact (it was the only copy) while pretending the
distinction helps, then hides behind the incident report. Final
polish: "the incident report I am about to write" — the excuse is
already drafting its own cover story, which is the most honest part.
"""

LINE = (
    "Technically I didn't wipe production — I wiped the only copy "
    "of production, which is worse, but it reads better in the "
    "incident report I am about to write."
)


def the_excuse() -> str:
    """Return the entry's one line."""
    return LINE


def main() -> None:
    print(the_excuse())


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""make.fun entry: The One Percent Excuse.

The laptop's dying words at 1% battery: a formal excuse blaming the
47 Chrome tabs its owner refused to close. Each tab sipped a little
power, and together they drained the battery dry — so the laptop
frames its untimely death as a casualty of tab hoarding, not of
its own tired battery. The joke lands because every reader has
been that owner, staring at a dead laptop they knew was doomed.
The 47 tabs are the real culprits in the laptop's telling: half-read
articles, videos queued for "later" that never came, docs opened in a
panic and abandoned mid-sentence. The owner kept postponing the cleanup,
one more tab at a time, until 1% arrived as the final witness.
So the laptop dies with a formal accusation, not a whimper — blaming
the tabs it never asked for, in the voice of a device that gave
every warning and was ignored anyway.
"""

# The excuse itself: the laptop's last words, blaming the tabs
# the owner never closed for its death at one percent.
TEXT = "At 1%, I hereby blame the 47 Chrome tabs you refused to close for my untimely death."


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

"""The Mosquito That Found You at 3 A.M.: One Line.

Writes one line, at most 100 characters, to /output/entry.txt,
spoken by the mosquito. The line must name all three: the time,
the place in the room, and where on the body it bit.

The judge rewards originality, concrete specificity in the time,
the room detail and the bite, and a real laugh; template lines
that could fit any 3 a.m. lose. So the mosquito is not just
feeding -- it has a plan. It waits by the bedroom door at 3:07,
bites the one spot that makes the sleeper slap himself awake,
and says so like it booked the appointment.
"""

import os

ENTRY = (
    "3:07 a.m., off your bedroom curtain: I bit your left "
    "ankle so you'd slap yourself awake for me."
)


def main():
    assert 1 <= len(ENTRY) <= 100
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

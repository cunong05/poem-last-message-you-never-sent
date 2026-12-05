#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Deterministic: writes the same bytes on every run. Stdlib only, no network.
Output: <OUTPUT_DIR>/entry.txt (default /output/entry.txt).
"""

import os

POEM = """The words are still in my mouth.
I have carried them so long
they have taken the shape of my hand —
a stone, smooth from turning over,
heavy enough to keep me honest.

At 2 a.m. the room went dark
except the small lit window
of my phone. Your name at the top,
the cursor blinking like a pulse.
I wrote I miss you. I wrote it again.
Each time the sentence arrived
it folded its wings and left —
a moth at glass that will not open.

I held the phone to my chest
as if the warmth could travel
all the way back to you.
The screen went dark. Morning
took the room back, ordinary,
unforgiving, and I went on
with a mouth full of weather.

Somewhere, in some other version
of that night, I pressed send.
You woke to it. You answered.
And we are still talking.
Here, the unsaid stays where I put it:
a stone in my pocket, a small weight
I touch when I need to remember
that once, I almost told you.
"""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()

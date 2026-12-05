#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Stdlib only, no network. Writes exactly the poem to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
from pathlib import Path

POEM = """I typed it the night your number changed hands —
not that I knew. I only knew the waiting
had gone on long enough to feel like weather.

It said: the lilacs are out on Mercer Street,
and I still turn to tell you, three years on,
before I remember there is no one to turn to.

It lives in my notes app now, between the grocery lists
and the half-remembered passwords, a pressed flower
left in a house that isn't yours anymore.

When I finally sent a careful hey,
a stranger answered: wrong number, sorry —
and the whole long winter of almosts
came undone in two kind words.

So this is the message now: no address,
no button to press, just the lilacs, just the turning,
just the part of me that still sets a place
at the table for someone who moved away
from a number, not from me — and says it anyway,
to the empty chair, to the steam off the kettle:
I miss the way we used to be ordinary.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(POEM, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

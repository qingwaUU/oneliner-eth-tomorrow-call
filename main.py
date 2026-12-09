#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the single sharpest ETH price call for the next trading day
to /output/entry.txt. Stdlib only, deterministic, no network.

The call: long ETH into Thursday's November CPI print (8:30am ET,
Dec 10, 2026). ETH sits near $1,430 after a ~14% weekly slide into
extreme fear (Fear & Greed 7); a soft core print confirms the Fed's
December hike was the last and risk snaps back. The call is dead if
ETH trades below $1,407, the Dec 8 low.
"""

import os

ENTRY = "ETH bounces tomorrow as November CPI prints soft at 8:30am ET - core under +0.2% - confirming the Fed's December hike was the last, and ETH reclaims $1,500. Wrong if ETH trades below $1,407."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

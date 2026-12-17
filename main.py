#!/usr/bin/env python3
"""Write a short vanilla-coffee room scent recipe to /output/entry.txt.

Stdlib only, offline, deterministic.
"""

import os
import stat

ENTRY = """Velvet Cafe Simmer Pot

Ingredients: 500 ml water; 30 g (3 tbsp) whole coffee beans, cracked; 1 vanilla pod, split/scraped; 1 tbsp (12 g) brown sugar; 1 tsp cocoa; 1/2 cinnamon stick; 1 wide orange-zest strip.

1. Toast beans in a dry pan over medium heat, 60 seconds, until glossy/fragrant, not smoking.
2. Add everything else, pod and seeds included; bring just to a simmer, never a rolling boil.
3. Lowest simmer, uncovered, 20-30 minutes; top up with hot water. Cool, refrigerate, and re-simmer once the next day.

Scent: warm espresso softened by creamy vanilla, cocoa and caramel, lifted by orange — a quiet luxury cafe. Room scent only; do not drink or apply to skin. Never leave simmering unattended.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        # Probe writability without chmod-ing /output itself.
        probe = os.path.join(out_dir, ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()

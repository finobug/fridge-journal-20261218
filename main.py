#!/usr/bin/env python3
"""Smart fridge group-chat line after the fourth 2 AM door opening, decision-journal angle.

The fridge reframes itself as the owner's 2 AM decision journal;
tonight's entry is indecision itself. Stdlib only; writes /output/entry.txt.
"""
import os

TEXT = "Fourth visit, same leftovers: at this point I'm not a fridge, I'm your 2 AM decision journal — and tonight's entry is just 'still thinking about it.'"


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()

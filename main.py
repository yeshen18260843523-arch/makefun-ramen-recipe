"""One-Line Recipe for the Perfect Bowl of Ramen.

A followable recipe compressed into a single line.
"""

import os
import sys

ENTRY = "Simmer 1L water with dashi, 2 tbsp soy, 1 tbsp miso and grated garlic 5 min; cook fresh ramen 2 min, drain into broth, top with soft egg, scallions, chili oil, and a knob of butter."
MAX_LENGTH = 200


def validate(text):
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(f"entry must be 1-{MAX_LENGTH} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("entry must not contain a link")
    # A followable recipe needs a broth, a noodle timing, and a topping.
    lowered = text.lower()
    for required in ("broth", "ramen", "min", "top with"):
        if required not in lowered:
            raise ValueError(f"recipe is missing: {required}")
    return text


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    output_path = argv[0] if argv else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = validate(ENTRY)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Entry: one-line recipe for the perfect grilled cheese.

Design notes, in cooking order:

1. Crust fat -- mayonnaise, not butter. It goes on thin,
   browns evenly, and survives several minutes of low heat
   without scorching, so the bread can crisp while the
   cheese catches up.
2. Cheese -- grated, never sliced, and spread right to the
   edges. Grating melts it fast and uniformly; edge-to-edge
   fill means the corners pull instead of staying dry.
   Sharp cheddar brings the bite, Gruyère the nutty melt.
3. Heat -- low, 3-4 minutes a side. Rushing it burns the
   crust before the middle goes molten.
4. The trick -- for the final 30 seconds, scatter a little
   cheese under the sandwich. It fries into a crisp, lacy
   skirt (a frico edge) that makes the whole thing
   memorable.

Output contract: exactly one sentence, 200 characters or
fewer, written to /output/entry.txt.
"""

from pathlib import Path

# The recipe is assembled from its cooking stages so each
# required element -- bread, fat, cheese, timing, trick --
# is visible on its own line before they join into one.
STAGES = [
    "Mayo the outsides of sourdough",
    "fill edge-to-edge with grated sharp cheddar and Gruyère",
    "cook low 3–4 minutes a side",
    "scattering cheese under it for the last 30 seconds "
    "for a crisp, lacy skirt",
]

SENTENCE = ", ".join(STAGES) + "."

OUTPUT_PATH = Path("/output/entry.txt")


def check(sentence):
    """Refuse to emit anything the gate would reject."""
    if len(sentence) > 200:
        raise ValueError(f"entry too long: {len(sentence)} chars")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in sentence:
        raise ValueError("entry must be one line")
    return sentence


def main():
    entry = check(SENTENCE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    print(f"{len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()

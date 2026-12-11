"""Entry for make.fun: Donut Duel: Recipes Go Head to Head.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

TEXT = 'Classic Glazed Yeast Donuts (makes 12)\nIngredients: 500g bread flour, 60g caster sugar, 7g instant yeast, 10g fine salt, 2 large eggs, 240ml warm milk (38C), 60g soft butter, oil for frying.\nGlaze: 200g icing sugar, 60ml whole milk, 1 tsp vanilla extract.\nMethod: Mix flour, sugar, yeast and salt, then add eggs and milk and knead 8 minutes until smooth. Work in the butter and knead 2 more minutes, then cover and rise 60 minutes until doubled. Roll to 1cm thick, cut 12 rings, and rest 30 minutes. Fry at 175C for 60-90 seconds per side until golden, drain 1 minute, then dip the warm tops in the glaze and serve.'

def write_entry(out_dir, text):
    """Write the entry, then read it back and verify it round-tripped."""
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt did not round-trip byte-for-byte"
    return path


def validate_entry(text):
    """A recipe entry must carry all sections and have clean line endings."""
    for section in ("Ingredients:", "Glaze:", "Method:"):
        assert section in text, f"recipe is missing its {section} section"
    lines = text.split("\n")
    assert all(line == line.rstrip() for line in lines), "recipe line has trailing whitespace"
    assert "\n\n" not in text, "recipe must not contain a blank line"
    assert text == text.strip(), "entry has leading/trailing whitespace"
    assert text.endswith("."), "entry must end with a full stop"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 1000, f"entry is {len(TEXT)} chars, limit 1000"
    validate_entry(TEXT)
    write_entry(out_dir, TEXT)

if __name__ == "__main__":
    main()

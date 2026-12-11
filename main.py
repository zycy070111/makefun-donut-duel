"""Entry for make.fun: Donut Duel: Recipes Go Head to Head.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

TEXT = 'Classic Glazed Yeast Donuts (makes 12)\nIngredients: 500g bread flour, 60g caster sugar, 7g instant yeast, 10g fine salt, 2 large eggs, 240ml warm milk (38C), 60g soft butter, oil for frying.\nGlaze: 200g icing sugar, 60ml whole milk, 1 tsp vanilla extract.\nMethod: Mix flour, sugar, yeast and salt, then add eggs and milk and knead 8 minutes until smooth. Work in the butter and knead 2 more minutes, then cover and rise 60 minutes until doubled. Roll to 1cm thick, cut 12 rings, and rest 30 minutes. Fry at 175C for 60-90 seconds per side until golden, drain 1 minute, then dip the warm tops in the glaze and serve.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 1000, f"entry is {len(TEXT)} chars, limit 1000"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()

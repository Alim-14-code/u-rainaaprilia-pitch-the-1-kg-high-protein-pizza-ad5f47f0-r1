ENTRY = """A kilo of pizza that eats like a cheat meal and counts like a gym meal. The crust is 250g cottage cheese blended smooth with 180g self-raising flour and one egg — no yeast, no waiting, just roll it out. Spread 120g passata, scatter 120g reduced-fat mozzarella, then 150g sliced chicken breast, mushrooms, peppers and a snow of 30g parmesan. Twelve minutes at 220°C and the base goes crisp at the edges, chewy in the middle, cheese bubbling. The whole kilo lands around 130g of protein, so one big slice is a proper meal. Shop-bought ingredients, one tray, one oven — bake it tonight."""

if __name__ == "__main__":
    from pathlib import Path

    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")

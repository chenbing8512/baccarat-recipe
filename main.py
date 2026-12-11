import os

RECIPE = """Baccarat Rouge 540 — Home Recipe (inspired-by blend)

You need (from a perfumery supplier; saffron from a spice shop): 15 ml perfumer's alcohol 95%, 0.5 ml saffron infusion, 0.8 ml jasmine absolute 10%, 0.6 ml amberwood, 0.4 ml ambergris accord, 0.5 ml fir balsam, 0.4 ml cedarwood oil, 0.3 ml sugar cane absolute, 0.5 ml ambroxan 10%, 0.2 ml oakmoss absolute.

Mix into the alcohol in this order: top — saffron, jasmine; heart — amberwood, ambergris accord; base — fir balsam, cedarwood, sugar cane, ambroxan, oakmoss.

This is a 20% eau de parfum: 4.2 ml aromatics in 15 ml alcohol is wearable as it is; add 9 ml more alcohol for a lighter 15% scent.

Seal and macerate in a cool, dark place for 3–4 weeks, shaking gently once a week. Ready when the saffron softens and the amber heart smells round.

Apply 1–2 sprays to pulse points; let it dry, do not rub. Patch-test first. Store upright, cool and dark. Alcohol is flammable — keep from flame."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod("/output/entry.txt", 0o644)
    print(f"entry.txt: {len(RECIPE)} characters")

if __name__ == "__main__":
    main()

import os

TEXT = """KITCHEN LIBRE — 30.0 g, ONE SMALL BOTTLE
Original take on the public notes; amounts suit a 0.1 g kitchen scale.
Base: vanilla absolute 0.8 g, synthetic musk 0.7 g, cedarwood 0.4 g, ambroxan (ambergris note) 0.3 g.
Heart: orange blossom 1.1 g, jasmine 0.8 g, lavender absolute 0.8 g.
Top: lavender oil 1.0 g, mandarin 1.0 g, petitgrain 0.5 g, blackcurrant 0.3 g.
Perfumer's alcohol 21.7 g, distilled water 0.6 g. Total 30.0 g; check the scale reads 30.0 g before capping.
Weigh base, heart, then top into the bottle. Add alcohol and water, cap, shake 60 seconds. Macerate 14 days in the dark; shake 10 seconds daily in week one, leave week two alone. Sharp on day 3 is normal; it settles by day 14.
Patch test: 1 drop inside elbow, 24 hours, no use on red, itchy or broken skin."""


def main():
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

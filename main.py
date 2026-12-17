import os

TEXT = (
    "After-Hours Café Vanilla-Coffee Room Scent\n"
    "At 7:40 p.m. Nadia sets it by her chair; by 8:05, the room is a café after closing—warm, quiet, sweet.\n"
    "750 ml water; 30 g whole medium-dark coffee beans, lightly cracked; 1 vanilla pod, split and scraped; 12 g dark brown sugar; 6 g cocoa nibs; 2 orange-peel strips (4 g, no pith); 1 g flaky salt.\n"
    "1) Toast beans and nibs dry for 90 seconds, until fragrant.\n"
    "2) Add everything to a small pan; hold a bare simmer near 85°C, never a rolling boil.\n"
    "3) Simmer uncovered 25 minutes; add 100 ml hot water if down a third. Reuse once tomorrow.\n"
    "Coffee leads, vanilla softens, cocoa bridges, orange lifts, salt tames bitterness: luxury, not syrup—dessert remembered, not served.\n"
    "Room scent only—never drink it, apply it to skin, or let the pan boil dry."
)


def main() -> None:
    out = "/output/entry.txt" if os.path.isdir("/output") else os.path.join("out", "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()


"""List every building, technology and unit order in a recorded game, as a spreadsheet.
Usage: python replay_to_csv.py game.aoe2record orders.csv
Needs: pip install mgz
"""
import csv, sys
from mgz.model import parse_match


def convert(source, target):
    with open(source, "rb") as f:
        match = parse_match(f)
    wanted = {"BUILD": "building", "RESEARCH": "technology", "DE_QUEUE": "unit"}
    count = 0
    with open(target, "w", newline="", encoding="utf-8") as f:
        sheet = csv.writer(f)
        sheet.writerow(["seconds", "player", "order", "thing", "x", "y"])
        for a in match.actions:
            if a.type.name not in wanted: continue
            place = a.position
            sheet.writerow([round(a.timestamp.total_seconds()), a.player.number if a.player else "", a.type.name,
                            a.payload.get(wanted[a.type.name], ""),
                            round(place.x) if place else "", round(place.y) if place else ""])
            count += 1
    return count


if __name__ == "__main__":
    print(convert(sys.argv[1], sys.argv[2]), "orders written")

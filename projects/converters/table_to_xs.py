"""Turn a spreadsheet of unit changes into an XS script.
Usage: python table_to_xs.py changes.csv changes.xs
The sheet needs the columns: player, unit_id, attribute, value     e.g.  1, 74, cHitpoints, 60
"""
import csv, sys


def convert(source, target):
    lines = ["// Made by table_to_xs.py. Change the spreadsheet, not this file.", "void applyTable() {"]
    with open(source, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f, skipinitialspace=True):
            lines.append(f"    xsEffectAmount(cSetAttribute, {int(row['unit_id'])}, {row['attribute'].strip()}, "
                         f"{float(row['value'])}, {int(row['player'])});")
    lines += ["}", ""]
    with open(target, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return len(lines) - 4


if __name__ == "__main__":
    print(convert(sys.argv[1], sys.argv[2]), "changes written")

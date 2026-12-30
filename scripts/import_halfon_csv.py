"""Fold knowledge/units/halfon_de_units.csv and halfon_de_techs.csv into the tables the dictionary uses.

Does not replace a row airef already gave. New rows are marked in the notes column.
A constant already listed is left on its old id, unless that row has no airef name and no script using it.

Usage: python3 scripts/import_halfon_csv.py
"""
import csv
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
UNITS = ROOT / "knowledge/units/halfon_de_units.csv"
TECHS = ROOT / "knowledge/units/halfon_de_techs.csv"
OBJECTS = ROOT / "knowledge/units/objects.csv"
TECH_TABLE = ROOT / "knowledge/technologies/technologies.csv"
CONSTS = ROOT / "knowledge/rms/object_constants.csv"
TERRAINS = ROOT / "knowledge/terrain/terrains.csv"

NOTE_UNIT = "Imported from halfon_de_units.csv. No airef row. Filed as standard because halfon does not give a game mode."
NOTE_TECH = "Imported from halfon_de_techs.csv. No airef row. Filed as standard because halfon does not give a game mode."


def read(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(path, rows):
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def words(s):
    return set(re.findall("[a-z]+", s.lower())) - {"the", "a", "of", "dlc"}


def main():
    units = read(UNITS)
    techs = read(TECHS)
    objects = read(OBJECTS)
    tech_rows = read(TECH_TABLE)
    consts = read(CONSTS)
    terrains = read(TERRAINS)

    terrain_names = {}
    for r in terrains:
        terrain_names[int(r["id"])] = " ".join(
            x for x in (r["rms_constant_2015_guide"], r["rms_constant_adex"], r["scenario_parser_name"]) if x
        )

    known_ids = {r["id"] for r in objects}
    added_objects = 0
    for u in units:
        if not u["localised_name"] or u["id"] in known_ids:
            continue
        objects.append({
            "id": u["id"],
            "name": u["localised_name"],
            "game_mode": "standard",
            "versions": "DE",
            "ai_name": "",
            "class": "",
            "building": "",
            "age": "",
            "civilization": "",
            "notes": NOTE_UNIT,
        })
        known_ids.add(u["id"])
        added_objects += 1
    objects.sort(key=lambda r: (r["game_mode"], int(r["id"])))

    known_techs = {r["id"] for r in tech_rows}
    added_techs = 0
    for t in techs:
        if not t["localised_name"] or t["id"] in known_techs:
            continue
        tech_rows.append({
            "id": t["id"],
            "name": t["localised_name"],
            "game_mode": "standard",
            "versions": "DE",
            "ai_name": "",
            "building": "",
            "age": "",
            "civilization": "",
            "notes": NOTE_TECH,
        })
        known_techs.add(t["id"])
        added_techs += 1
    tech_rows.sort(key=lambda r: (r["game_mode"], int(r["id"])))

    by_const = {r["constant"]: r for r in consts}
    added_consts = 0
    moved = []
    for u in units:
        name = u["rms_const"]
        if not name:
            continue
        i = int(u["id"])
        label = u["localised_name"]
        if name in by_const:
            row = by_const[name]
            if row["id"] != u["id"] and not row["airef_de_name"] and row["scripts_agreeing"] in ("", "0"):
                moved.append((name, row["id"], u["id"]))
                row["id"] = u["id"]
                if label and not row["adex_name"]:
                    row["adex_name"] = label
            continue
        const_words = words(name.replace("_", " "))
        flat = "".join(re.findall("[a-z]+", re.sub("^DLC_", "", name).lower()))
        terrain = terrain_names.get(i, "")
        flat_terrain = terrain.replace("_", "").lower()
        if name.endswith("_CLASS"):
            status = "class_not_object"
        elif (len(const_words) > 1 and const_words == words(terrain.replace("_", " "))) or (
            len(flat) >= 6 and flat in flat_terrain
        ):
            status = "terrain_not_object"
        elif label and const_words and not any(w[:4] in label.lower().replace(" ", "") for w in const_words):
            status = "check_name"
        else:
            status = "single_source"
        row = {
            "constant": name,
            "id": u["id"],
            "adex_name": label,
            "airef_de_name": "",
            "status": status,
            "scripts_agreeing": "0",
            "other_ids_in_scripts": "",
        }
        consts.append(row)
        by_const[name] = row
        added_consts += 1
    consts.sort(key=lambda r: int(r["id"]))

    write(OBJECTS, objects)
    write(TECH_TABLE, tech_rows)
    write(CONSTS, consts)
    print(f"objects +{added_objects} -> {len(objects)}")
    print(f"technologies +{added_techs} -> {len(tech_rows)}")
    print(f"constants +{added_consts} -> {len(consts)}; ids moved: {moved}")


if __name__ == "__main__":
    main()

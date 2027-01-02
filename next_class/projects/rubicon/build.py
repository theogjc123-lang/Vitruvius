"""Check the files of Rubicon against each other, then pack the mod: out/Rubicon/ and out/Rubicon.zip

Setup:  pip install pillow
Run:    python build.py
Every number that two files share is written down once, here. The program puts it where it belongs.
"""
import json, math, re, shutil, sys, zipfile
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
NAME, SOURCE, OUT = "Rubicon", HERE / "source", HERE / "out"

RIVER, BEACH, BANK = 2, 4, 7        # half widths in tiles, from the middle of the water; beyond BANK you are ashore
LEGION = 5                          # soldiers across the river that count as a crossing
GOAL_CROSSER = 101                  # the goal through which senate.xs speaks to Senatus.per
FORDS = (-28, 0, 28)                # places along the river, in percent; 0 is the middle, + is east
FORD_REACH = 8                      # how far from the river each end of a ford lies, in percent

# Players in the game -> (places along the river, distance of the homes from it), in percent.
HOMES = {2: ((0,), 22), 4: ((-20, 20), 16), 6: ((-28, 0, 28), 13.5), 8: ((-36, -12, 12, 36), 12.5)}

# source file -> its place in the mod
FILES = {"Rubicon.rms": "random-map-scripts", "rubicon.xs": "xs", "river.xs": "xs", "senate.xs": "xs",
         "Senatus.per": "ai", "Senatus/town.per": "ai"}


def position(along, north):
    """land_position in percent. 99 0 is the north corner of the map, 99 99 the east corner."""
    return round(50 + (along + north) / math.sqrt(2), 1), round(50 + (along - north) / math.sqrt(2), 1)


def land(x, y, *lines):
    return "\n  ".join(["create_land {", "terrain_type GRASS", f"land_position {x} {y}", *lines]) + "\n}"


def ford_lands():
    return "\n".join(land(*position(along, side * FORD_REACH), "base_size 1", "number_of_tiles 9", f"zone {zone + i}")
                     for i, along in enumerate(FORDS) for side, zone in ((1, 10), (-1, 20)))


def fords():
    return "\n".join(f"create_connect_land_zones {10 + i} {20 + i} {{\n  replace_terrain WATER SHALLOW\n  terrain_size WATER 2 0\n}}"
                     for i in range(len(FORDS)))


def homes():
    """One block for each size of game. Seat 1 sits north of the river, seat 2 south of it, and so on."""
    text, word = [], "if"
    for players in range(2, 9):
        places, distance = HOMES[players + players % 2]
        text.append(f"{word} {players}_PLAYER_GAME")
        word = "elseif"
        for seat in range(1, players + 1):
            x, y = position(places[(seat - 1) // 2], distance if seat % 2 else -distance)
            text.append(land(x, y, "base_size 8", "number_of_tiles 120", f"assign_to_player {seat}"))
    return "\n".join(text + ["endif"])


def finished():
    """Every source file with its marks filled in."""
    marks = {"FORD_LANDS": ford_lands(), "HOMES": homes(), "FORDS": fords(), "RIVER": RIVER, "BEACH": BEACH,
             "BANK": BANK, "LEGION": LEGION, "GOAL_CROSSER": GOAL_CROSSER}
    used, texts = set(), {}
    for name in FILES:
        text = (SOURCE / name).read_text(encoding="utf-8")
        used |= set(re.findall(r"@(\w+)@", text))
        texts[name] = re.sub(r"@(\w+)@", lambda m: str(marks[m[1]]), text)
    if used != set(marks): sys.exit(f"No file uses the marks {set(marks) - used}")
    return texts


def check(texts):
    """A wrong name between two files gives no error in the game. So look here."""
    faults = []
    xs = {n for n in texts if n.endswith(".xs")}
    hooks = [("Rubicon.rms", r"#includeXS (\S+)")] + [(n, r'(?m)^include "([^"]+)";') for n in xs] + [("Senatus.per", r'\(include "([^"]+)"\)')]
    loaded = {"Rubicon.rms", "Senatus.per"}
    for name, pattern in hooks:
        for target in re.findall(pattern, texts[name]):
            loaded.add(target)
            if target not in xs: faults.append(f"{name} loads {target}, which does not exist")
    for part in re.findall(r'\(load "([^"]+)"\)', texts["Senatus.per"]):
        loaded.add(part + ".per")
        if part + ".per" not in texts: faults.append(f"Senatus.per loads {part}, which does not exist")
    faults += [f"{n} is never loaded" for n in texts if n not in loaded]
    for call in re.findall(r'xs-script-call "(\w+)"', texts["Senatus.per"]):
        if not re.search(rf"\b(?:bool|int|void) {call}\(\)", texts["senate.xs"]):
            faults.append(f"Senatus.per calls {call}, but senate.xs has no such function without parameters")
    if texts["Senatus.per"].rfind("(load ") > texts["Senatus.per"].find("(include "):
        faults.append("Senatus.per: every load must come before the include")
    return faults


def icon(players=4, size=256):
    """The map seen from above, in the game's diamond shape, with clear corners."""
    big = size * 4
    half, step = big / 2, big * math.sqrt(2) / 200          # step: one percent of the map
    picture = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    draw = ImageDraw.Draw(picture)
    draw.polygon([(0, half), (half, 0), (big, half), (half, big)], fill="#6f8f3a")
    draw.polygon([(0, half), (big, half), (half, big)], fill="#a3a347")
    for reach, colour in ((BEACH, "#ead9a8"), (RIVER, "#3f7fa6")):
        w = reach * step * 100 / 168                         # drawn for the medium map, 168 tiles
        draw.polygon([(0, half), (w, half - w), (big - w, half - w), (big, half), (big - w, half + w), (w, half + w)], fill=colour)
    for along in FORDS:
        draw.rectangle([half + along * step - 14, half - 18, half + along * step + 14, half + 18], fill="#9cc4cf")
    places, distance = HOMES[players]
    for along in places:
        for north in (distance, -distance):
            x, y = half + along * step, half - north * step
            draw.ellipse([x - 38, y - 38, x + 38, y + 38], fill="#b3202a", outline="#ffffff", width=8)
    return picture.resize((size, size), Image.LANCZOS)


def main():
    texts = finished()
    faults = check(texts)
    if faults: sys.exit("Not built:\n  " + "\n  ".join(faults))
    mod = OUT / NAME
    if mod.exists(): shutil.rmtree(mod)
    common = mod / "resources/_common"
    for name, folder in FILES.items():
        place = common / folder / name
        place.parent.mkdir(parents=True, exist_ok=True)
        place.write_text(texts[name], encoding="utf-8")
    (common / "ai/Senatus.ai").write_text("")               # the empty file puts the name in the game's list
    icon().save(common / f"random-map-scripts/{NAME}.png")
    flat = Image.new("RGB", (256, 256), "#f4eddc"); flat.paste(icon(), mask=icon()); flat.save(mod / "thumbnail.jpg")
    info = {"Author": "Vitruvius", "CacheStatus": 0, "Description": "Cross the river, and it is war.", "Title": NAME}
    (mod / "info.json").write_text(json.dumps(info), encoding="utf-8")
    # In the zip, the folders must sit at the top, not inside a folder with the mod's name.
    with zipfile.ZipFile(OUT / f"{NAME}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in mod.rglob("*") if p.is_file()):
            z.writestr(zipfile.ZipInfo(f.relative_to(mod).as_posix(), (2000, 1, 1, 0, 0, 0)), f.read_bytes(), zipfile.ZIP_DEFLATED)
    print("Built", NAME)


if __name__ == "__main__":
    main()

"""Build the mod folder and its zip: out/Gift of the Nile/ and out/Gift of the Nile.zip

Setup:  pip install pillow
Run:    python build.py
Widths and places are written down once, here. The program puts them into the map and into the XS.
"""
import json, math, shutil, zipfile
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
NAME, OUT = "Gift of the Nile", HERE / "out"

RIVER, BEACH, BLACK_LAND = 3, 4, 12      # half widths in tiles, measured from the middle of the water
FORDS = (-28, 0, 28)                     # places along the river, in percent; 0 is the middle, + is north
FORD_REACH = 8                           # how far from the river each end of a ford lies, in percent

# Players in the game -> (places along the river, distance of the homes from it), in percent.
# On the usual map size for each number of players, that distance is about 27 tiles.
HOMES = {2: ((0,), 22), 4: ((-20, 20), 16), 6: ((-28, 0, 28), 13.5), 8: ((-36, -12, 12, 36), 12.5)}
USUAL_SIZE = {2: 120, 4: 168, 6: 200, 8: 220}


def position(along, east):
    """land_position in percent. On screen, north is the 99 0 corner and east is the 99 99 corner."""
    return round(50 + (along + east) / math.sqrt(2), 1), round(50 + (east - along) / math.sqrt(2), 1)


def ford_lands():
    lands = []
    for i, along in enumerate(FORDS):
        for side, zone in ((-1, 10 + i), (1, 20 + i)):
            x, y = position(along, side * FORD_REACH)
            lands.append(f"""create_land {{
  terrain_type DESERT
  land_position {x} {y}
  base_size 1
  number_of_tiles 9
  zone {zone}
}}""")
    return "\n".join(lands)


def fords():
    return "\n".join(f"""create_connect_land_zones {10 + i} {20 + i} {{
  replace_terrain WATER SHALLOW
  terrain_size WATER 2 0
}}""" for i in range(len(FORDS)))


def homes():
    """One block for each size of game. Seat 1 sits west of the river, seat 2 east of it, and so on."""
    text, word = [], "if"
    for most, (places, distance) in HOMES.items():
        for players in (most - 1, most):
            if players == 1: continue
            text.append(f"{word} {players}_PLAYER_GAME")
            word = "elseif"
            for seat in range(1, players + 1):
                x, y = position(places[(seat - 1) // 2], distance if seat % 2 == 0 else -distance)
                text.append(f"""create_land {{
  terrain_type DESERT
  land_position {x} {y}
  base_size 8
  number_of_tiles 120
  assign_to_player {seat}
}}""")
    return "\n".join(text + ["endif"])


def fill(source, parts):
    text = (HERE / "source" / source).read_text(encoding="utf-8")
    for mark, new in parts.items():
        if mark not in text: raise SystemExit(f"{source} must contain {mark}")
        text = text.replace(mark, str(new))
    return text


def map_script():
    return fill(f"{NAME}.rms", {"@FORD_LANDS@": ford_lands(), "@HOMES@": homes(), "@FORDS@": fords(),
                                "@BLACK_LAND@": BLACK_LAND, "@BEACH@": BEACH, "@RIVER@": RIVER})


def xs_script():
    return fill("nile.xs", {"@BLACK_LAND@": BLACK_LAND})


def icon(size=256, players=4):
    """The map seen from above, in the game's diamond shape, with clear corners."""
    big = size * 4
    picture = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    draw = ImageDraw.Draw(picture)
    half, wide = big / 2, lambda tiles: big * tiles * math.sqrt(2) / USUAL_SIZE[players] / 2
    for reach, colour in ((None, "#d8b36a"), (BLACK_LAND, "#6f8f3a"), (BEACH, "#ead9a8"), (RIVER, "#3f7fa6")):
        w = half if reach is None else wide(reach)
        draw.polygon([(half - w, w), (half, 0), (half + w, w), (half + w, big - w), (half, big), (half - w, big - w)], fill=colour)
    for along in FORDS:
        y = big * (.5 - along * math.sqrt(2) / 200)
        draw.rectangle([half - wide(RIVER), y - 14, half + wide(RIVER), y + 14], fill="#9cc4cf")
    places, distance = HOMES[players]
    for along in places:
        for east in (-distance, distance):
            x, y = big * (.5 + east * math.sqrt(2) / 200), big * (.5 - along * math.sqrt(2) / 200)
            draw.ellipse([x - 38, y - 38, x + 38, y + 38], fill="#b3202a", outline="#ffffff", width=8)
    return picture.resize((size, size), Image.LANCZOS)


def main():
    mod = OUT / NAME
    if mod.exists(): shutil.rmtree(mod)
    maps, xs = mod / "resources/_common/random-map-scripts", mod / "resources/_common/xs"
    maps.mkdir(parents=True); xs.mkdir(parents=True)
    (maps / f"{NAME}.rms").write_text(map_script(), encoding="utf-8")
    (xs / "nile.xs").write_text(xs_script(), encoding="utf-8")
    icon().save(maps / f"{NAME}.png")
    flat = Image.new("RGB", (256, 256), "#f4eddc"); flat.paste(icon(), mask=icon()); flat.save(mod / "thumbnail.jpg")
    info = {"Author": "Vitruvius", "CacheStatus": 0, "Description": "Farm by the river, and the flood pays you.", "Title": NAME}
    (mod / "info.json").write_text(json.dumps(info), encoding="utf-8")
    # In the zip, the folders must sit at the top, not inside a folder with the mod's name.
    with zipfile.ZipFile(OUT / f"{NAME}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in mod.rglob("*") if p.is_file()):
            z.writestr(zipfile.ZipInfo(f.relative_to(mod).as_posix(), (2000, 1, 1, 0, 0, 0)), f.read_bytes(), zipfile.ZIP_DEFLATED)
    print("Built", NAME)


if __name__ == "__main__":
    main()

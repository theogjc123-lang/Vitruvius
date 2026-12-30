"""Build the mod folder and its zip: out/Seven Hills of Rome/ and out/Seven Hills of Rome.zip

Setup:  pip install pillow
Run:    python build.py
Each hill is written down once, here. The program puts it into the map and into the XS.
"""
import json, math, shutil, zipfile
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
NAME, OUT = "Seven Hills of Rome", HERE / "out"

# Name, compass bearing from the Palatine (None: the middle itself), height.
HILLS = [("The Palatine", None, 4), ("The Quirinal", 0, 3), ("The Viminal", 60, 3), ("The Esquiline", 120, 3),
         ("The Caelian", 180, 3), ("The Aventine", 240, 3), ("The Capitoline", 300, 3)]
RING = 20            # distance of the outer hills from the middle, in percent of the map's width
FIRST_LAND_ID = 11


def position(bearing):
    """land_position in percent. On screen, north is the 99 0 corner and east is the 99 99 corner."""
    if bearing is None: return 50, 50
    north, east = math.cos(math.radians(bearing)), math.sin(math.radians(bearing))
    return round(50 + RING * (north + east) / math.sqrt(2)), round(50 + RING * (east - north) / math.sqrt(2))


def lands():
    return "\n".join(f"""create_land {{  /* {name} */
  terrain_type DIRT
  land_position {position(bearing)[0]} {position(bearing)[1]}
  base_size 5
  number_of_tiles 60
  base_elevation {height}
  land_id {FIRST_LAND_ID + i}
}}""" for i, (name, bearing, height) in enumerate(HILLS))


def flags():
    return "\n".join(f"""create_object FLAG_A {{
  place_on_specific_land_id {FIRST_LAND_ID + i}
  set_gaia_object_only
  max_distance_to_players 0
}}""" for i in range(len(HILLS)))


def xs_hills():
    return "\n".join(f'    addHill({i}, "{name}", {position(bearing)[0]}, {position(bearing)[1]});'
                     for i, (name, bearing, _) in enumerate(HILLS))


def fill(source, parts):
    text = (HERE / "source" / source).read_text(encoding="utf-8")
    for mark, new in parts.items():
        if text.count(mark) != 1: raise SystemExit(f"{source} must contain {mark} exactly once")
        text = text.replace(mark, new)
    return text


def icon(size=256):
    """The map seen from above, in the game's diamond shape, with clear corners."""
    big = size * 4
    picture = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    draw = ImageDraw.Draw(picture)
    spot = lambda x, y: (big * (x + y) / 200, big * (100 + y - x) / 200)
    draw.polygon([(0, big / 2), (big / 2, 0), (big, big / 2), (big / 2, big)], fill="#6f8f3a", outline="#3d4f22", width=20)
    for _, bearing, height in HILLS:
        x, y = spot(*position(bearing))
        for radius, colour in ((66, "#4f6829"), (56, "#a07a4a"), (34, "#c79a5e")):
            draw.ellipse([x - radius, y - radius, x + radius, y + radius], fill=colour)
        draw.line([x, y, x, y - 62], fill="#40301c", width=9)
        draw.polygon([(x, y - 62), (x + 46, y - 46), (x, y - 30)], fill="#b3202a" if height == 3 else "#d9a520")
    return picture.resize((size, size), Image.LANCZOS)


def main():
    if len(HILLS) != 7: raise SystemExit("seven_hills.xs expects seven hills")
    mod = OUT / NAME
    if mod.exists(): shutil.rmtree(mod)
    maps, xs = mod / "resources/_common/random-map-scripts", mod / "resources/_common/xs"
    maps.mkdir(parents=True); xs.mkdir(parents=True)
    (maps / f"{NAME}.rms").write_text(fill(f"{NAME}.rms", {"@HILLS@": lands(), "@FLAGS@": flags()}), encoding="utf-8")
    (xs / "seven_hills.xs").write_text(fill("seven_hills.xs", {"@HILLS@": xs_hills()}), encoding="utf-8")
    icon().save(maps / f"{NAME}.png")
    flat = Image.new("RGB", (256, 256), "#f4eddc"); flat.paste(icon(), mask=icon()); flat.save(mod / "thumbnail.jpg")
    info = {"Author": "Vitruvius", "CacheStatus": 0, "Description": "Seven hills pay gold to whoever holds them.", "Title": NAME}
    (mod / "info.json").write_text(json.dumps(info), encoding="utf-8")
    # In the zip, the folders must sit at the top, not inside a folder with the mod's name.
    with zipfile.ZipFile(OUT / f"{NAME}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in mod.rglob("*") if p.is_file()):
            z.writestr(zipfile.ZipInfo(f.relative_to(mod).as_posix(), (2000, 1, 1, 0, 0, 0)), f.read_bytes(), zipfile.ZIP_DEFLATED)
    print("Built", NAME)


if __name__ == "__main__":
    main()

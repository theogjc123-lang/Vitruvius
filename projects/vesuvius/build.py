"""Build the mod folder and its zip: out/Vesuvius/ and out/Vesuvius.zip

Setup:  pip install pillow
Run:    python build.py
"""
import json, shutil, zipfile
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
NAME, OUT = "Vesuvius", HERE / "out"

CRATER, HEIGHT = 5, 7        # half the width of the crater in tiles, and how high it stands
SLOPE_ENDS = CRATER + HEIGHT  # the slope spreads one tile for every level
ASH_REACH = SLOPE_ENDS + 2    # the ash falls a little beyond the foot of the mountain
MARKS = {"@CRATER@": CRATER, "@HEIGHT@": HEIGHT, "@ASH_REACH@": ASH_REACH}


def fill(source):
    text = (HERE / "source" / source).read_text(encoding="utf-8")
    for mark, value in MARKS.items():
        text = text.replace(mark, str(value))
    if "@" in text: raise SystemExit(f"{source} has a mark that build.py does not know")
    return text


def icon(size=256, tiles=168):
    """The map seen from above, in the game's diamond shape, with clear corners."""
    big = size * 4
    picture = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    draw, half = ImageDraw.Draw(picture), big / 2
    draw.polygon([(0, half), (half, 0), (big, half), (half, big)], fill="#6f8f3a", outline="#3d4f22", width=20)
    for reach, colour in ((SLOPE_ENDS, "#8a9c3f"), (SLOPE_ENDS - 2, "#6b6560"), (CRATER, "#4a4542"), (2, "#d2502a")):
        r = big * reach * 2 / tiles
        draw.polygon([(half - r, half), (half, half - r), (half + r, half), (half, half + r)], fill=colour)
    return picture.resize((size, size), Image.LANCZOS)


def main():
    mod = OUT / NAME
    if mod.exists(): shutil.rmtree(mod)
    maps, xs = mod / "resources/_common/random-map-scripts", mod / "resources/_common/xs"
    maps.mkdir(parents=True); xs.mkdir(parents=True)
    (maps / f"{NAME}.rms").write_text(fill(f"{NAME}.rms"), encoding="utf-8")
    (xs / "vesuvius.xs").write_text(fill("vesuvius.xs"), encoding="utf-8")
    icon().save(maps / f"{NAME}.png")
    flat = Image.new("RGB", (256, 256), "#f4eddc"); flat.paste(icon(), mask=icon()); flat.save(mod / "thumbnail.jpg")
    info = {"Author": "Vitruvius", "CacheStatus": 0, "Description": "One great mountain, and the best gold on its slopes. It erupts.", "Title": NAME}
    (mod / "info.json").write_text(json.dumps(info), encoding="utf-8")
    # In the zip, the folders must sit at the top, not inside a folder with the mod's name.
    with zipfile.ZipFile(OUT / f"{NAME}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in mod.rglob("*") if p.is_file()):
            z.writestr(zipfile.ZipInfo(f.relative_to(mod).as_posix(), (2000, 1, 1, 0, 0, 0)), f.read_bytes(), zipfile.ZIP_DEFLATED)
    print("Built", NAME)


if __name__ == "__main__":
    main()

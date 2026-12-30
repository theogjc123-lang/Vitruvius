"""Build the mod folder and its zip: out/Teutoburg/ and out/Teutoburg.zip

Setup:  pip install pillow
Run:    python build.py
"""
import json, math, shutil, zipfile
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
NAME, OUT = "Teutoburg", HERE / "out"


def icon(forest="#24452b", ground="#7f9a4a", path="#8a6a3f", size=256, players=4):
    """The map seen from above, in the game's diamond shape, with clear corners."""
    big, tiles = size * 4, 168
    picture = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    draw, half = ImageDraw.Draw(picture), big / 2
    draw.polygon([(0, half), (half, 0), (big, half), (half, big)], fill=forest)
    spot = lambda angle, reach: (half + big * reach * math.cos(angle) / math.sqrt(2), half + big * reach * math.sin(angle) / math.sqrt(2))
    def clearing(at, radius):
        r = big * radius / tiles / math.sqrt(2)
        draw.ellipse([at[0] - r, at[1] - r, at[0] + r, at[1] + r], fill=ground)
    homes = [spot(math.pi / 4 + i * 2 * math.pi / players, .38) for i in range(players)]
    glades = [spot(i * math.pi / 2 + .2, .24) for i in range(4)]            # in the game they lie elsewhere every time
    for at in homes: draw.line([at, (half, half)], fill=path, width=26)
    for at in homes: clearing(at, 12)
    for at in glades: clearing(at, 5)
    clearing((half, half), 9)
    return picture.resize((size, size), Image.LANCZOS)


def main():
    mod = OUT / NAME
    if mod.exists(): shutil.rmtree(mod)
    maps = mod / "resources/_common/random-map-scripts"
    maps.mkdir(parents=True)
    shutil.copy(HERE / "source" / f"{NAME}.rms", maps)
    icon().save(maps / f"{NAME}.png")
    flat = Image.new("RGB", (256, 256), "#f4eddc"); flat.paste(icon(), mask=icon()); flat.save(mod / "thumbnail.jpg")
    info = {"Author": "Vitruvius", "CacheStatus": 0, "Description": "One great wood, one narrow road to every home.", "Title": NAME}
    (mod / "info.json").write_text(json.dumps(info), encoding="utf-8")
    # In the zip, the folders must sit at the top, not inside a folder with the mod's name.
    with zipfile.ZipFile(OUT / f"{NAME}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in mod.rglob("*") if p.is_file()):
            z.writestr(zipfile.ZipInfo(f.relative_to(mod).as_posix(), (2000, 1, 1, 0, 0, 0)), f.read_bytes(), zipfile.ZIP_DEFLATED)
    print("Built", NAME)


if __name__ == "__main__":
    main()

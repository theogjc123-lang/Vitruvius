"""Build the mod folder and its zip: out/Teutoburg/ and out/Teutoburg.zip

Setup:  pip install pillow
Run:    python build.py
Both maps come from one file, source/Teutoburg.rms. What differs between them is in SEASONS, and only there.
"""
import json, math, re, shutil, zipfile
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
NAME, OUT = "Teutoburg", HERE / "out"

# The name of each map in the game -> what its marks become, and the three colours of its icon.
SEASONS = {
    "Teutoburg": dict(
        FOREST="PINE_FOREST", GROUND="GRASS", PATH=5, GLADE=9, TREE="PINETREE",        # 5: fallen leaves, 9: a drier grass
        BERRIES=6, SHEEP=8, DEER=6, WOLVES=1, colours=("#24452b", "#7f9a4a", "#8a6a3f")),
    "Teutoburg Winter": dict(
        FOREST="SNOW_FOREST", GROUND="SNOW", PATH=72, GLADE=73, TREE="SNOWPINETREE",  # 72: undergrowth in snow, 73: thin snow
        BERRIES=4, SHEEP=10, DEER=3, WOLVES=3, colours=("#5d7a76", "#eef3f4", "#a9a08c")),
}


def fill(season):
    """The map script with every mark replaced. Stops if a mark has no value, or a value has no mark."""
    text = (HERE / "source" / f"{NAME}.rms").read_text(encoding="utf-8")
    values = {k: v for k, v in SEASONS[season].items() if k != "colours"}
    marks = set(re.findall(r"@(\w+)@", text))
    if marks != set(values): raise SystemExit(f"{season}: the map and SEASONS disagree about {sorted(marks ^ set(values))}")
    return re.sub(r"@(\w+)@", lambda m: str(values[m[1]]), text)


def icon(forest, ground, path, size=256, players=4):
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
    for season, values in SEASONS.items():
        (maps / f"{season}.rms").write_text(fill(season), encoding="utf-8")
        icon(*values["colours"]).save(maps / f"{season}.png")
    small = icon(*SEASONS[NAME]["colours"])
    flat = Image.new("RGB", (256, 256), "#f4eddc"); flat.paste(small, mask=small); flat.save(mod / "thumbnail.jpg")
    info = {"Author": "Vitruvius", "CacheStatus": 0, "Description": "One great wood, one narrow road to every home. In summer and in winter.", "Title": NAME}
    (mod / "info.json").write_text(json.dumps(info), encoding="utf-8")
    # In the zip, the folders must sit at the top, not inside a folder with the mod's name.
    with zipfile.ZipFile(OUT / f"{NAME}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in mod.rglob("*") if p.is_file()):
            z.writestr(zipfile.ZipInfo(f.relative_to(mod).as_posix(), (2000, 1, 1, 0, 0, 0)), f.read_bytes(), zipfile.ZIP_DEFLATED)
    print("Built", " and ".join(SEASONS))


if __name__ == "__main__":
    main()

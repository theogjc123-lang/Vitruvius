"""Write colab/giant.ipynb: one wish becomes a map with many layouts.    python3 colab/make_giant_notebook.py"""
import json
from pathlib import Path
import make_notebook, make_library_notebook as talk
from make_workshop_notebook import for_building

CELLS = [
("text", """# The giant workshop: one wish, many layouts, one great map

The great tournament maps are long for two reasons: they hold many layouts, of which the game chooses one each time, and their coasts and forests are drawn point by point. Here Vitruvius does both.

**What to do**
1. Write your wish in **box 4**, and how many layouts you want. Begin with 3, to see whether you like them.
2. Menu: **Runtime, then Run all**. Choose *Run anyway* when Google warns you, then allow Google Drive.
3. Box 5 builds the map and then shows a picture of every layout, turned as the small map in the game is.

**It takes a while:** every layout is a map of its own, written in nine parts. Each finished part is kept in your Drive, in `Vitruvius/giants`. If Google stops the page, choose *Run all* again and it goes on.

When you are done, choose **Runtime, then Disconnect and delete runtime**.""")] + for_building(talk.CELLS[1:4]) + [
("code", """#@title 4. Your wish, and his list of layouts
wish = "The wars of Caesar in Gaul: great rivers, dark forests and besieged hill towns." #@param {type:"string"}
layouts = 3 #@param {type:"slider", min:1, max:30, step:1}
think_again = False #@param {type:"boolean"}
#@markdown Tick `think_again` for a new list. Untick it before you press *Run all* another time.
import giant
ROOM = DRIVE / "giants"; ROOM.mkdir(parents=True, exist_ok=True)
file = ROOM / "lists.json"
lists = json.loads(file.read_text(encoding="utf-8")) if file.exists() else {}
key = f"{RUN} | {wish}"
have = [tuple(x) for x in lists.get(key, [])] if not think_again else []
if len(have) < layouts:
    if think_again:          # at no temperature he would only say the same again, so he is told what he gave before
        old = [tuple(x) for x in lists.get(key, [])]
        have = giant.read_layouts(library.once(ask([{"role": "system", "content": library.SYSTEM}, {"role": "user", "content": giant.layouts_question(wish, min(layouts, 8), old)}])), old)[:layouts]
    have += giant.make_layouts(ask, wish, layouts - len(have), have)
    lists[key] = have; file.write_text(json.dumps(lists, ensure_ascii=False), encoding="utf-8")
names = have[:layouts]
if not names: raise SystemExit("He gave no list that can be read. Write the wish a little longer, and run this box again.")
print("\\n".join(f"{i}. {a}: {b}" for i, (a, b) in enumerate(names, 1)))
if len(names) < layouts: print(f"\\nHe found only {len(names)} that differ. The map will hold those.")"""),
("code", """#@title 5. Build it (long; every finished part is kept)
two_versions = False #@param {type:"boolean"}
#@markdown With `two_versions` he writes some parts of every layout twice. That takes about half as long again.
import hashlib, re
from IPython.display import Image, display
folder = ROOM / ("_".join(re.findall(r"[a-z0-9]+", wish.lower())[:5]) + f"_{len(names)}_" + hashlib.sha1(json.dumps([RUN, wish, names, two_versions]).encode()).hexdigest()[:5])
try: made = giant.build(ask, wish, names, folder, versions=2 if two_versions else 1)
except KeyboardInterrupt: raise SystemExit("\\nStopped. The finished parts are kept: run this box again to go on.")
for i, (name, _) in enumerate(names, 1):
    picture = folder / f"layout_{i:02}.png"
    if picture.exists(): print(f"\\nLayout {i}: {name}"); display(Image(filename=str(picture), width=360))
print("\\n" + (folder / "report.md").read_text(encoding="utf-8").split("## Layout 1:")[0])
print("The map:", folder / "map.rms" if not made["missing"] else "not finished, for these are missing: " + "; ".join(made["missing"]) + ". Run this box again with a new wish.")"""),
]


if __name__ == "__main__":
    path = Path(__file__).with_name("giant.ipynb")
    path.write_text(json.dumps(make_notebook.notebook(CELLS), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Wrote", path.name, "with", len(CELLS), "cells")

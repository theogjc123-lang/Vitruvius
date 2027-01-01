"""Write colab/doctor.ipynb: the Map Doctor. No model and no GPU.    python3 colab/make_doctor_notebook.py"""
import json
from pathlib import Path
import make_notebook

CELLS = [
("text", """# The Map Doctor

Bring him any random map script, yours or another's. He says what is broken, writes a mended copy, draws the map, looks whether it is fair, and writes a briefing for the players.

No GPU and no Google Drive are needed. Everything here is done by plain programs that look things up, so nothing is invented. Your own file is never changed.

**To see how it works:** menu, **Runtime, then Run all**. He will treat a sick map of ours.

**For your own map:**
1. In box 2, set `bring` to *a file from this device* or *pasted in box 1*.
2. For a pasted map, clear all of box 1 but its first line, and paste the script under it. Then press the round button of box 1.
3. Press the round button of box 2.

**An old map, for the Definitive Edition?** Set `make_it_fit_for_DE`. *So that it plays as before* changes only what the new game reads otherwise than the old one: above all the hills, which would come out in the wrong size. *And improve it* also adds what DE offers: even hills, round distances, gold that is not stuck in a wood. You get a picture before and after. To see it at work, choose *an old tournament map* in `bring`."""),
("code", """%%writefile pasted_map.rms
/* Leave the line above as it is. Paste your map here, in place of this one. */"""),
("code", """#@title 2. The visit
bring = "the sick example" #@param ["the sick example", "an old tournament map", "a file from this device", "pasted in box 1"]
map_size = "Medium (168)" #@param ["Tiny (120)", "Small (144)", "Medium (168)", "Normal (200)", "Large (220)", "Huge (240)"]
players = 4 #@param {type:"slider", min:2, max:8, step:1}
make_it_fit_for_DE = "no" #@param ["no", "so that it plays as before", "and improve it"]
it_was_made_for = "I do not know" #@param ["I do not know", "the old game (AoC, HD, UserPatch)", "the Definitive Edition"]
take_out_idle_lines = False #@param {type:"boolean"}
download_the_new_map = True #@param {type:"boolean"}

import re, sys
from pathlib import Path
if not Path("Vitruvius").exists():
    !git clone -q --depth 1 https://github.com/theogjc123-lang/Vitruvius.git
if "Vitruvius/colab" not in sys.path: sys.path[:0] = ["Vitruvius/colab", "Vitruvius/scripts"]
import survey
from IPython.display import Image, Markdown, display

if bring == "a file from this device":
    from google.colab import files
    sent = files.upload()
    if not sent: raise SystemExit("No file came. Press the button again and choose your .rms file.")
    name, data = next(iter(sent.items()))
elif bring == "pasted in box 1": name, data = "pasted_map", Path("pasted_map.rms").read_bytes()
elif bring == "an old tournament map":
    file = Path("Vitruvius/rms/aoc-rms-master/data/SYNC2017/SYNC_Black_Forest.rms"); name, data = file.stem, file.read_bytes()
    if make_it_fit_for_DE == "no": make_it_fit_for_DE = "and improve it"
else: name, data = "The_Sick_River", Path("Vitruvius/examples/The_Sick_River.rms").read_bytes()
name = re.sub(r"\\W+", "_", Path(name).stem).strip("_") or "map"
size = {"Tiny": "TINY_MAP", "Small": "SMALL_MAP", "Medium": "MEDIUM_MAP", "Normal": "LARGE_MAP", "Large": "HUGE_MAP", "Huge": "GIGANTIC_MAP"}[map_size.split()[0]]
report, made = survey.consult(survey.read_file(data), Path("visits") / name, name, size, players, take_out_idle_lines,
    convert={"no": "", "so that it plays as before": "keep", "and improve it": "improve"}[make_it_fit_for_DE], made_for={"I": "", "the old": "old", "the Def": "DE"}[it_was_made_for[:7] if it_was_made_for[0] == "t" else "I"])
display(Markdown(report))
for file in made:
    if file.suffix == ".png": print("\\nBefore:" if "_before_" in file.name else "\\nThe map now:"); display(Image(filename=str(file), width=700))
mended = [f for f in made if f.suffix == ".rms"]
if mended and download_the_new_map:
    try:
        from google.colab import files
        files.download(str(mended[0]))
    except Exception as problem: print("The download did not start:", problem, "- you find the file under", mended[0])"""),
]


if __name__ == "__main__":
    book = make_notebook.notebook(CELLS); book["metadata"].pop("accelerator", None); book["metadata"].get("colab", {}).pop("gpuType", None); book["cells"][1]["metadata"] = {}          # the box for pasting must lie open
    path = Path(__file__).with_name("doctor.ipynb")
    path.write_text(json.dumps(book, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Wrote", path.name, "with", len(CELLS), "cells")

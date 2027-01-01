"""Write colab/great.ipynb: one giant map, written chapter by chapter.    python3 colab/make_great_notebook.py"""
import json
from pathlib import Path
import make_notebook, make_library_notebook as talk

def with_septimus(cells):
    """Only Septimus has learned to write in chapters: crowned or not, he works here."""
    (kind, code), old = cells[1], code_of_choice(cells[1][1]); a, b = old
    return [cells[0], (kind, code[:a] + '''if RUN == "the best": RUN = "seventh_run"
TRAINED = next((DRIVE / RUN / f for f in ("builder", "full_strength", "vitruvius_lora") if (DRIVE / RUN / f / "adapter_model.safetensors").exists()), None)
if TRAINED is None:
    raise SystemExit("Septimus has not finished his training, or this is another Google account. He alone has learned to write a map in chapters. Come back when box 5 of his notebook has said: Saved.")
''' + code[b:]), cells[2]]
def code_of_choice(code):
    a = code.index('if RUN == "the best":'); b = code.index('PLACE = DRIVE / "library"'); return a, b


CELLS = [
("text", """# The great workshop: one giant map, chapter by chapter

No answer is long enough for a map of 100,000 characters. So Septimus first writes a table of contents, and then one chapter after the other. Before each chapter a program shows him what stands there already; afterwards it checks his work and joins it to the rest.

**Septimus must have finished his training first** (box 5 of his own notebook). If he is not there yet, box 2 says so and stops.

**What to do**
1. Write your wish in **box 4** and choose how many chapters. **Begin with 12** to see what he can do. Forty and more make a true giant.
2. Menu: **Runtime, then Run all**. Choose *Run anyway* when Google warns you, then allow Google Drive.
3. Read his table of contents under box 4. If you do not like it, press the round button at the top left of box 5 to stop, tick `think_again` in box 4, and run box 4. Untick it again, and run box 5.

**It takes a while:** every chapter takes some minutes, and a large map some hours. Each finished chapter is kept in your Drive, in `Vitruvius/great`. If Google stops the page, choose *Run all* again and he goes on with the next chapter.

**You never get half a map.** If a chapter will not succeed, he says so and keeps the others. Only a whole map becomes a file, signed `Vitruvio Factum`.

When you are done, choose **Runtime, then Disconnect and delete runtime**.""")] + with_septimus(talk.CELLS[1:4]) + [
("code", """#@title 4. Your wish, and his table of contents
wish = "The valley of the Rhine in the days of Caesar: a great river with three fords, dark forests on the far bank, and relics in the old groves." #@param {type:"string"}
chapters = 12 #@param {type:"slider", min:8, max:60, step:1}
think_again = False #@param {type:"boolean"}
#@markdown Tick `think_again` for another table. It begins the map afresh; the earlier one stays in your Drive. Untick it before you press *Run all* another time.
import great, hashlib, re
ROOM = DRIVE / "great"; ROOM.mkdir(parents=True, exist_ok=True)
file = ROOM / "tables.json"; tables = json.loads(file.read_text(encoding="utf-8")) if file.exists() else {}
key = f"{RUN} | {chapters} | {wish}"; mine = tables.setdefault(key, [])
if not mine or think_again:
    lines, found = great.make_contents(ask, wish, chapters, had=mine[-1] if mine else None)
    if found: raise SystemExit("He gave no table that can stand: " + "; ".join(found) + ". Write the wish a little differently, or choose fewer chapters, and run this box again.")
    if lines in mine: print("He found nothing new, so this is a table that he gave before. Change the wish a little if you want another.\\n"); mine.remove(lines)
    mine.append(lines); file.write_text(json.dumps(tables, ensure_ascii=False), encoding="utf-8")
contents = mine[-1]
print("\\n".join(f"{i}. {l}" for i, l in enumerate(contents, 1)))
if len(contents) != chapters: print(f"\\nHe planned {len(contents)} chapters, not {chapters}. That will do.")"""),
("code", """#@title 5. Write it (long; every finished chapter is kept)
show_him_writing = False #@param {type:"boolean"}
from IPython.display import Image, display
folder = ROOM / ("_".join(re.findall(r"[a-z0-9]+", wish.lower())[:5]) + "_" + hashlib.sha1(json.dumps([RUN, wish, contents]).encode()).hexdigest()[:6])
try: made = great.build(lambda m: ask(m, most=5000, aloud=show_him_writing), wish, folder, contents=contents, say=lambda s: print(s, flush=True))
except KeyboardInterrupt: raise SystemExit("\\nStopped. The finished chapters are kept: run this box again to go on.")
if not made["file"]: print(f"\\nThe map is not finished. {made['chapters']} chapters stand, and they are kept. Run this box again: he will be asked in another way. If the same chapter fails three times, tick think_again in box 4.")
else:
    said, picture = great.report(folder)
    if picture: print("\\nA sketch of the map, turned as the small map in the game is:"); display(Image(filename=str(picture), width=420))
    print("\\n" + said + "\\nThe map:", made["file"], "\\nIn Google Drive: Vitruvius, great,", folder.name + ", great_map.rms")"""),
]


if __name__ == "__main__":
    path = Path(__file__).with_name("great.ipynb"); path.write_text(json.dumps(make_notebook.notebook(CELLS), indent=1, ensure_ascii=False) + "\n", encoding="utf-8"); print("Wrote", path.name, "with", len(CELLS), "cells")

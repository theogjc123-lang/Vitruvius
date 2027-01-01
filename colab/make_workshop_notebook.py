"""Write colab/workshop.ipynb.    python3 colab/make_workshop_notebook.py"""
import json
from pathlib import Path
import make_notebook, make_library_notebook as talk

def for_building(cells):
    """The best builder comes first, even if another talks better."""
    (kind, code), old = cells[1], 'TRAINED = DRIVE / RUN / "vitruvius_lora"\n'
    assert code.count(old) == 1 and code.count('if RUN == "the best":\n') == 1
    code = code.replace('if RUN == "the best":\n', 'BUILDERS = {"seventh_run": "builder", "sixth_run": "builder", "fifth_run": "full_strength"}      # the best builder, though perhaps not the best talker\nif RUN == "the best": RUN = next((r for r, f in BUILDERS.items() if (DRIVE / r / f / "adapter_model.safetensors").exists()), RUN)\nif RUN == "the best":\n')
    code = code.replace(old, old + 'if RUN in BUILDERS and (DRIVE / RUN / BUILDERS[RUN] / "adapter_model.safetensors").exists(): TRAINED = DRIVE / RUN / BUILDERS[RUN]\n')
    return [cells[0], (kind, code), cells[2]]


CELLS = [
("text", """# The workshop: Vitruvius builds a long map

He does not write it in one breath. He makes a plan, builds the map in ten parts, and the checker reads each part before the next begins. A program joins them into one `map.rms`.

**What to do**
1. Write your wish in **box 4**.
2. Menu: **Runtime, then Run all**. Choose *Run anyway* when Google warns you, then allow Google Drive.
3. Read the plan under box 4. If you want it otherwise, write what in `change`, then run box 4 and box 5 again.

Every map gets its own folder in your Drive, in `Vitruvius/workshop`, with the script and a report of what happened. If Google stops the page, choose *Run all* again: finished parts are kept.

When you are done, choose **Runtime, then Disconnect and delete runtime**.""")] + for_building(talk.CELLS[1:4]) + [
("code", """#@title 4. Your wish, and his plan
wish = "Two great islands with a shallow ford between them, and rich gold in the middle. Make it feel like the crossing of the Rubicon." #@param {type:"string"}
change = "" #@param {type:"string"}
import workshop
ROOM = DRIVE / "workshop"; ROOM.mkdir(parents=True, exist_ok=True)
kept = json.loads((ROOM / "plan.json").read_text(encoding="utf-8")) if (ROOM / "plan.json").exists() else {}
same = kept.get("wish") == wish and kept.get("run") == RUN
if same and kept["change"] == change: plan = kept["plan"]
else: plan = workshop.make_plan(ask, wish, change, kept["plan"] if same and change else None)
(ROOM / "plan.json").write_text(json.dumps({"wish": wish, "change": change, "run": RUN, "plan": plan}, ensure_ascii=False), encoding="utf-8")
print("His plan\\n--------\\n" + workshop.show_plan(plan))"""),
("code", """#@title 5. Build it (ten parts; this takes a while)
two_versions = True #@param {type:"boolean"}
#@markdown With `two_versions` he writes some parts twice, and the game chooses between them each time the map is made.
folder = workshop.room_for(ROOM, wish, plan)
try: made = workshop.build(lambda m: ask(m, aloud=True), wish, plan, folder, versions=2 if two_versions else 1, say=lambda s: print("\\n=====", s))
except KeyboardInterrupt: raise SystemExit("\\nStopped. The finished parts are kept: run this box again to go on.")
print("\\n\\n" + (folder / "report.md").read_text(encoding="utf-8"))
print("The map:", folder / "map.rms" if not made["missing"] else "not finished, for these are missing: " + ", ".join(made["missing"]) + ". Run this box again with a new wish or plan.")"""),
]


if __name__ == "__main__":
    path = Path(__file__).with_name("workshop.ipynb")
    path.write_text(json.dumps(make_notebook.notebook(CELLS), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Wrote", path.name, "with", len(CELLS), "cells")

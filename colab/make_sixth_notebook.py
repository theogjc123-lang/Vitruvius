"""Write colab/sixth_run.ipynb.    python3 colab/make_sixth_notebook.py
Sextus, the builder: whole maps, signed and complete. Three exams, and a crown for building apart from the crown for talking."""
import json
from pathlib import Path
import make_notebook, make_fifth_notebook as fifth

change = fifth.change
_, INSTALL, SETTINGS, LOAD, MEASURE, TRAIN, EXAM, MARKS, TALK = [text for _, text in fifth.CELLS]
AT_MOST = {**fifth.AT_MOST, "maps_v1": 0, "vitruvius_v1": 40, "library_v1": 80, "costs_v1": 20, "denials_v1": 40, "restored_v1": 40, "part_v1": 250, "giant_v1": 90, "giant_v2": 70, "part_v2": 60, "part_v3": 110, "mending_v4": 20, "doctor_v1": 110, "whole_v1": 115}

CELLS = [
("text", """# Vitruvius, the sixth run: Sextus, the builder

**What to do:** in the menu, choose **Runtime, then Run all**. Choose *Run anyway* when Google warns you, then allow Google Drive: **allow everything it asks for**. Look at box 2 before you go and play. It must say **Drive works**. If it does not, the notebook stops there and nothing is lost but a minute.

Keep this page open and the screen awake. If Google stops it, open it again and choose *Run all*: it goes on where it stopped. When box 7 has spoken, choose **Runtime, then Disconnect and delete runtime**.

What is new:
- He learns from whole maps: complete, rich, and signed `Vitruvio Factum` as the last line. The old skeletons no longer teach him.
- He learns the workshop, the giant workshop and the map doctor.
- **An incomplete map is never handed over.** A program looks at every map. If something is missing he writes it again, and if it is still not whole he says so.
- **Three exams, longer than before:** 71 tasks in the workshop, 12 whole maps that must hold what was asked for, and the old exam of 42 questions.
- Two crowns. If he builds better than Tertius and the untrained one, the two workshops will use him. If he also talks better than Tertius, he takes his place everywhere.

He starts afresh. The earlier ones are not touched. This one is saved beside them, in `Vitruvius/sixth_run`."""),
("code", INSTALL),
("code", change(SETTINGS, (json.dumps(fifth.AT_MOST), json.dumps(AT_MOST)), ("import helpers, library, class_notes, workshop_exam", 'import helpers, library, class_notes, workshop_exam, whole_exam\nworkshop_exam.PAPERS = ["workshop", "workshop_2"]'),
    ("MyDrive/Vitruvius/fifth_run", "MyDrive/Vitruvius/sixth_run"), ('"/content/fifth_run"', '"/content/sixth_run"'),
    ('PLACE.mkdir(parents=True, exist_ok=True)\nprint("Results go to", PLACE)', """PLACE.mkdir(parents=True, exist_ok=True)
import time
proof = PLACE / "drive_test.txt"; word = f"Vitruvius was here {time.time()}"
try: proof.write_text(word); good = proof.read_text() == word
except OSError as problem: good = False; print(problem)
if not good: raise SystemExit("Google Drive is open, but nothing can be written there. Is it full? Nothing is trained until this works.")
print("Drive works." if "/drive/" in str(PLACE) else "No Drive.", "Results go to", PLACE)
print("Open Google Drive now: the folder Vitruvius/sixth_run with the file drive_test.txt should be there.")"""))),
("code", LOAD),
("code", change(MEASURE, ("everything, _ = helpers.choose_lessons(count, 10**9)\n", "everything, _ = helpers.choose_lessons(count, 10**9)\neverything, skeletons = class_notes.only_whole_maps(everything, count=count)     # a map of his own must be complete, rich and signed, or it does not teach\n"),
    ("  aside += disagree + early", "  aside += disagree + early + skeletons"))),
("code", TRAIN),
("code", change(EXAM, ("#@title 6. The two exams", "#@title 6. The three exams"), ("def ask(messages, most=1500, aloud=False):", "def ask(messages, most=6000, aloud=False):          # room for a whole map"),
    ("shop = lambda t:", """def one_map(t):          # the whole map in one answer, with the library's notes, and no second try
    asked = library.with_notes(t["question"], library.look_up(t["question"]))
    return {"answer": library.once(ask([{"role": "system", "content": library.SYSTEM}, {"role": "user", "content": asked}], most=4500))}
shop = lambda t:"""),
    ('old_exam = lambda q: library.reply(ask, [], q["question"])', 'old_exam = lambda q: library.reply(lambda m: ask(m, most=3000), [], q["question"])'), ("ask(workshop_exam.prompt(t))", "ask(workshop_exam.prompt(t), most=1500)"),
    ('    sit(f"workshop_{name}", workshop_exam.tasks(), shop)\n', '    sit(f"workshop_{name}", workshop_exam.tasks(), shop)\n    sit(f"whole_{name}", whole_exam.tasks(), one_map)\n'),
    ('sit("workshop_untrained", workshop_exam.tasks(), shop)', 'sit("workshop_untrained", workshop_exam.tasks(), shop); sit("whole_untrained", whole_exam.tasks(), one_map)'),
    ('sit("workshop_third", workshop_exam.tasks(), shop)', 'sit("workshop_third", workshop_exam.tasks(), shop); sit("whole_third", whole_exam.tasks(), one_map)'),
    ('print("Both exams are done.")', 'else: print("Tertius is not in this Drive, so he did not sit the exams.")\nprint("All three exams are done.")'))),
("code", """#@title 7. The marks, and the two crowns
import re, shutil
ALL = [("Untrained", "untrained"), ("Tertius", "third"), ("Sextus, half strength", "half"), ("Sextus, full strength", "full")]
shop_table, shop_every, shop_marks = workshop_exam.report([(n, PLACE / f"workshop_{f}.jsonl") for n, f in ALL])
map_table, map_every, map_marks = whole_exam.report([(n, PLACE / f"whole_{f}.jsonl") for n, f in ALL])
old = helpers.compare(PLACE / "report.md", "The sixth run: Sextus, the builder", [("Tertius, with his library", PLACE.parent / "third_run/after.jsonl"), ("Sextus, half strength", PLACE / "exam_half.jsonl"), ("Sextus, full strength", PLACE / "exam_full.jsonl")])
old_marks = {n: int(re.search(r"^Total: (\\d+)", helpers.marks(PLACE / f"exam_{n}.jsonl"), re.M)[1]) for n in ("half", "full")}
SHOP, MAPS = 2 * len(workshop_exam.tasks()), 7 * len(whole_exam.tasks())
best_shop, best_maps = (max(v for n, v in m.items() if not n.startswith("Sextus")) for m in (shop_marks, map_marks))
builds = {n: shop_marks[f"Sextus, {n} strength"] > best_shop and map_marks[f"Sextus, {n} strength"] > best_maps for n in ("half", "full")}
WHICH = max(("half", "full"), key=lambda n: (builds[n], shop_marks[f"Sextus, {n} strength"] / SHOP + map_marks[f"Sextus, {n} strength"] / MAPS))
builder, STRENGTH = builds[WHICH], {"half": 0.5, "full": 1}[WHICH]; talker = builder and old_marks[WHICH] > BEAT
workshop_exam.PAPERS = ["workshop"]; first = workshop_exam.report([("him", PLACE / f"workshop_{WHICH}.jsonl")])[2]["him"]; workshop_exam.PAPERS = ["workshop", "workshop_2"]
verdict = (f"At {WHICH} strength Sextus earns {shop_marks[f'Sextus, {WHICH} strength']} of {SHOP} in the workshop (to beat: {best_shop}), {map_marks[f'Sextus, {WHICH} strength']} of {MAPS} for whole maps (to beat: {best_maps}), and {old_marks[WHICH]} of 93 in the old exam (to beat: {BEAT}).\\n\\n"
    + ("**Ave, Sexte! He is crowned as builder:** the workshop and the giant workshop use him from now on." if builder else "**Not crowned as builder.** The workshops go on with the one they had.")
    + (" **He is crowned as talker too**, and the other notebooks use him." if talker else " For talking, Tertius stays.") + f"\\n\\nOn the 38 tasks that Quintus also sat, he earns {first} of 76. Quintus had 66.")
head, answers = (PLACE / "report.md").read_text(encoding="utf-8").split("## Every answer", 1)
losses = json.loads((PLACE / "losses.json").read_text()) if (PLACE / "losses.json").exists() else []
(PLACE / "report.md").write_text(head.replace("## Marks", verdict + "\\n\\n## The workshop\\n\\n" + shop_table + "\\n\\n## Whole maps\\n\\n" + map_table + "\\n\\n## The old exam", 1) + "## Lessons\\n\\n" + lessons_table
    + "\\n\\nLoss, from first to last: " + ", ".join(f"{x:.2f}" for x in losses[::max(1, len(losses) // 12)]) + "\\n\\n## Every whole map\\n\\n" + map_every + "\\n\\n## Every answer in the workshop\\n\\n" + shop_every + "\\n\\n## Every answer in the old exam" + answers, encoding="utf-8")
print(old + "\\n\\nThe workshop\\n" + shop_table + "\\n\\nWhole maps\\n" + map_table + "\\n\\n" + verdict.replace("**", ""))

put_in(HIM, STRENGTH)
for folder, earned in ((PLACE / "builder", builder), (PLACE / "vitruvius_lora", talker)):       # the other notebooks look for him here, at the strength that won
    if earned:
        folder.mkdir(exist_ok=True)
        for f in HIM.iterdir():
            if f.is_file() and f.name != "adapter_model.safetensors": shutil.copy(f, folder / f.name)
        save_file({k: (v * STRENGTH if "lora_B" in k else v).contiguous() for k, v in load_file(HIM / "adapter_model.safetensors").items()}, folder / "adapter_model.safetensors", metadata={"format": "pt"})
    elif folder.exists(): shutil.rmtree(folder)          # made by this box alone, on an earlier press
if talker: shutil.copy(PLACE / f"exam_{WHICH}.jsonl", PLACE / "after.jsonl")
print("\\nThe whole report, with every answer:", PLACE / "report.md")"""),
("code", change(TALK, ('if got["mended"]: print("\\n--- His best answer: ---\\n\\n" + got["answer"])', 'if got["mended"] or got.get("withheld"): print("\\n--- " + ("Not finished, so it is not given: ---" if got.get("withheld") else "His best answer: ---") + "\\n\\n" + got["answer"])\nfile = library.keep_map(got["answer"], PLACE / "maps")\nif file: print("\\n---\\nThe whole map, signed, is saved in your Drive:", file)'),
    ('"Hello, Vitruvius! How are you today?"', '"Make me a map with a river that seems to run from high ground to low ground."'))),
]


if __name__ == "__main__":
    path = Path(__file__).with_name("sixth_run.ipynb")
    path.write_text(json.dumps(make_notebook.notebook(CELLS), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Wrote", path.name, "with", len(CELLS), "cells")

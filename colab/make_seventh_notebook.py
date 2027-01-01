"""Write colab/seventh_run.ipynb.    python3 colab/make_seventh_notebook.py
Septimus, the builder of giants. He starts afresh on lessons in which no pack of maps passes for one map. Each lesson is read once; the run takes several sittings and goes on by itself."""
import json
from pathlib import Path
import make_notebook, make_sixth_notebook as sixth

change = sixth.change
_, INSTALL, SETTINGS, LOAD, MEASURE, TRAIN, EXAM, MARKS, TALK = [text for _, text in sixth.CELLS]
AT_MOST = {"maps_v1": 0, "maps_long_v1": 0, "features_v1": 0, "scripts_v1": 6, "projects_v1": 6, "vitruvius_v1": 150, "costs_v1": 20, "denials_v1": 60, "library_v1": 80, "restored_v1": 40, "talk_v1": 80, "mending_v1": 30, "mending_v2": 10, "sense_v1": 20, "sense_v2": 50,
           "giant_v1": 90, "giant_v2": 50, "part_v1": 130, "part_v2": 30, "part_v3": 60, "mending_v3": 20, "mending_v4": 15, "doctor_v1": 80, "wounds_v1": 320, "joined_v1": 200, "pieces_v1": 50, "variants_v1": 60, "guide_v1": 420, "xs_guide_v1": 220, "ai_guide_v1": 260}
FIRST = '("workshop_2", "workshop_3")'

CELLS = [
("text", """# Vitruvius, the seventh run: Septimus, the builder of giants

**What to do:** in the menu, choose **Runtime, then Run all**. Choose *Run anyway* when Google warns you, then allow Google Drive: **allow everything it asks for**. Look at box 2 before you go. It must say **Drive works**.

**This run needs several sittings,** for he has much to read. Google gives a free GPU for some hours and then takes it away. That is no misfortune: his place is saved in your Drive every 25 steps. Come back the next day, open this page again and choose *Run all*. He goes on where he stopped. Box 5 shows the steps; when it reaches the last one, the exams begin, and they too go on where they stopped.

When box 7 has spoken, choose **Runtime, then Disconnect and delete runtime**.

What is new:
- **He starts afresh, on clean lessons.** Many files of our library held a dozen maps under the name of one. They are cut apart now, and every lesson made from them is made anew.
- **Giant maps, chapter by chapter.** He learns from real maps of 100,000 to 480,000 characters how one is planned, written in chapters and joined. The great workshop builds with him in the same way.
- He learns map variants, bug and cure, pieces that work together, Zetnus's guide, the XS language and AI scripts.
- **An incomplete map is never handed over.**
- **Longer exams:** the workshop, whole maps, the old exam, and eight new papers.

The earlier ones are not touched. This one is saved beside them, in `Vitruvius/seventh_run`."""),
("code", INSTALL),
("code", change(SETTINGS, (json.dumps(sixth.AT_MOST), json.dumps(AT_MOST)), ("TIMES = 2 ", "TIMES = 1 "), ("import helpers, library, class_notes, workshop_exam, whole_exam", "import helpers, library, class_notes, workshop_exam, whole_exam, new_exams"),
    ('workshop_exam.PAPERS = ["workshop", "workshop_2"]', 'workshop_exam.PAPERS = ["workshop_2", "workshop_3"]'), ("MyDrive/Vitruvius/sixth_run", "MyDrive/Vitruvius/seventh_run"), ('"/content/sixth_run"', '"/content/seventh_run"'), ("the folder Vitruvius/sixth_run", "the folder Vitruvius/seventh_run"))),
("code", LOAD),
("code", change(MEASURE, ("(a few minutes)", "(five to ten minutes, the first time only)"))),
("code", change(TRAIN, ('    try:\n        trainer.train(', '    there = helpers.last_saved_point(PLACE / "saved_points")\n    print("He goes on from", Path(there).name if there else "the beginning", "- if Google stops him, run all again tomorrow: nothing is lost.")\n    try:\n        trainer.train('))),
("code", change(EXAM, ("#@title 6. The three exams", "#@title 6. The exams"), ('shop = lambda t:', '''def newer(t):          # the newer papers: with the library beside him, except where the workshop asks without it
    if t["paper"] in new_exams.BARE: return {"answer": ask([{"role": "system", "content": library.SYSTEM}, {"role": "user", "content": t["question"]}], most=5000)}
    return {"answer": library.reply(lambda m: ask(m, most=5000), [], t["question"])["answer"]}
shop = lambda t:'''),
    ('    sit(f"exam_{name}", helpers.questions(), old_exam)\n', '    sit(f"exam_{name}", helpers.questions(), old_exam)\n    sit(f"new_{name}", new_exams.tasks() if name == "full" else new_exams.tasks(["great", "joined"]), newer)\n'),
    ('sit("whole_untrained", whole_exam.tasks(), one_map)', 'sit("whole_untrained", whole_exam.tasks(), one_map); sit("new_untrained", new_exams.tasks(), newer)'), ('print("All three exams are done.")', 'print("All exams are done.")'))),
("code", change(MARKS, ('("Sextus, half strength", "half"), ("Sextus, full strength", "full")]', '("Septimus, half strength", "half"), ("Septimus, full strength", "full")]\nnew_table, new_every, new_marks = new_exams.report([(n, PLACE / f"new_{f}.jsonl") for n, f in ALL])'),
    ('"The sixth run: Sextus, the builder"', '"The seventh run: Septimus, the builder of giants"'), ('("Sextus, half strength", PLACE / "exam_half.jsonl"), ("Sextus, full strength", PLACE / "exam_full.jsonl")', '("Septimus, half strength", PLACE / "exam_half.jsonl"), ("Septimus, full strength", PLACE / "exam_full.jsonl")'),
    ('n.startswith("Sextus")', 'n.startswith("Septimus")'), ('shop_marks[f"Sextus, {n} strength"] > best_shop and map_marks[f"Sextus, {n} strength"] > best_maps', 'shop_marks[f"Septimus, {n} strength"] > best_shop and map_marks[f"Septimus, {n} strength"] > best_maps'),
    ('shop_marks[f"Sextus, {n} strength"] / SHOP + map_marks[f"Sextus, {n} strength"] / MAPS', 'shop_marks[f"Septimus, {n} strength"] / SHOP + map_marks[f"Septimus, {n} strength"] / MAPS'),
    ('workshop_exam.PAPERS = ["workshop"]; first = workshop_exam.report([("him", PLACE / f"workshop_{WHICH}.jsonl")])[2]["him"]; workshop_exam.PAPERS = ["workshop", "workshop_2"]\n', ''),
    ("strength Sextus earns {shop_marks[f'Sextus, {WHICH} strength']}", "strength Septimus earns {shop_marks[f'Septimus, {WHICH} strength']}"), ("{map_marks[f'Sextus, {WHICH} strength']}", "{map_marks[f'Septimus, {WHICH} strength']}"), ("**Ave, Sexte! He", "**Ave, Septime! He"),
    (' + f"\\n\\nOn the 38 tasks that Quintus also sat, he earns {first} of 76. Quintus had 66.")', ')'),
    ('map_table + "\\n\\n## The old exam"', 'map_table + "\\n\\n## The newer papers\\n\\n" + new_table + "\\n\\n## The old exam"'), ('"\\n\\n## Every answer in the workshop\\n\\n" + shop_every', '"\\n\\n## Every answer in the workshop\\n\\n" + shop_every + "\\n\\n## Every answer in the newer papers\\n\\n" + new_every'),
    ('"\\n\\nWhole maps\\n" + map_table', '"\\n\\nWhole maps\\n" + map_table + "\\n\\nThe newer papers\\n" + new_table'))),
("code", TALK),
]


if __name__ == "__main__":
    path = Path(__file__).with_name("seventh_run.ipynb"); path.write_text(json.dumps(make_notebook.notebook(CELLS), indent=1, ensure_ascii=False) + "\n", encoding="utf-8"); print("Wrote", path.name, "with", len(CELLS), "cells")

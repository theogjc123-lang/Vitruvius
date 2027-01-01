"""Write colab/fifth_run.ipynb.    python3 colab/make_fifth_notebook.py
He learns the workshop, more gently, and is examined at two strengths. He is crowned only if he is better than those before him."""
import json
from pathlib import Path
import make_notebook, make_third_notebook as third

change = third.change
_, INSTALL, SETTINGS, LOAD, MEASURE, TRAIN, EXAM, TALK = [text for _, text in third.CELLS]
AT_MOST = {"vitruvius_v1": 60, "costs_v1": 30, "denials_v1": 60, "library_v1": 110, "restored_v1": 60, "talk_v1": 70, "mending_v1": 40, "maps_v1": 10, "maps_long_v1": 0, "scripts_v1": 10,
           "sense_v1": 0, "sense_v2": 0, "mending_v2": 0, "features_v1": 0, "giant_v1": 0, "part_v2": 0, "mending_v4": 0, "giant_v2": 0, "part_v3": 0, "doctor_v1": 0, "whole_v1": 0}
OLD = 'AT_MOST = {"maps_v1": 25, "vitruvius_v1": 150, "costs_v1": 60, "denials_v1": 90, "mending_v1": 90, "features_v1": 0, "plan_v1": 0, "part_v1": 0, "mending_v3": 0, "giant_v1": 0, "part_v2": 0, "mending_v4": 0, "giant_v2": 0, "part_v3": 0, "doctor_v1": 0, "whole_v1": 0}   # only so many lessons from these files'
ASK = EXAM[EXAM.index("from transformers import"):EXAM.index("FastLanguageModel.for_inference(model)")]

CELLS = [
("text", """# Vitruvius, the fifth run: he learns the workshop

**What to do:** in the menu, choose **Runtime, then Run all**. Choose *Run anyway* when Google warns you, then allow Google Drive, with the same Google account as before.

Keep this page open and the screen awake. If Google stops it, open it again and choose *Run all*: it goes on where it stopped. When box 7 has spoken, choose **Runtime, then Disconnect and delete runtime**.

What is new:
- Lessons for the workshop: from a wish to a plan, and from the plan to one part of a real map.
- Fewer of the old lessons, and none of the fourth run's lessons on good sense.
- He learns at half the old pace.
- Two exams instead of one, so **the end takes longer than before**. He sits both at half strength and at full strength.
- He is crowned only if he earns more than 67 of 93 in the old exam **and** beats the untrained one and Tertius in the workshop. If not, the other notebooks go on using Tertius.

He starts afresh. The earlier ones are not touched. This one is saved beside them, in `Vitruvius/fifth_run`."""),
("code", INSTALL),
("code", change(SETTINGS, (OLD, "PACE = 1e-4           # half of what the earlier runs used\nBEAT = 67             # marks of 93: the best so far\nAT_MOST = " + json.dumps(AT_MOST) + "   # only so many lessons from these files"),
    ('sys.path.insert(0, "Vitruvius/colab")\nimport helpers, library, class_notes', 'sys.path[:0] = ["Vitruvius/colab", "Vitruvius/scripts"]\nimport helpers, library, class_notes, workshop_exam'),
    ("Vitruvius/third_run", "Vitruvius/fifth_run"), ("/content/third_run", "/content/fifth_run"), ('SECOND = PLACE.parent / "second_run"\n', ""))),
("code", LOAD),
("code", change(MEASURE,
    ('elif any((PLACE / "saved_points").glob("checkpoint-*")) or (PLACE / "vitruvius_lora").exists():\n    LONGEST = 4096                    # begun before this box could measure\n', ""),
    ("kept = [x for x in everything", "chosen_lessons = PLACE / f\"lessons_{LONGEST}.json\"      # kept in Drive: new lessons in the library cannot disturb a run that has begun\nif chosen_lessons.exists():\n    kept, lessons_table = json.loads(chosen_lessons.read_text(encoding=\"utf-8\"))\n    print(\"The same lessons as before.\")\nelse:\n  kept = [x for x in everything"),
    ("\nleft_out = [", "\n  left_out = ["), ("\nprint(len(left_out)", "\n  print(len(left_out)"), ('\nprint("Laying', '\n  print("Laying'), ("\nkept, disagree", "\n  kept, early = class_notes.choose(kept, {f: 3 * n for f, n in AT_MOST.items()})     # no notes for lessons that he will not read\n  kept, disagree"),
    ("\nkept, aside", "\n  kept, aside"), ("\naside += disagree", "\n  aside += disagree + early"), ("\nprint(sum(", "\n  print(sum("),
    ("\nlessons_table = ", "\n  lessons_table = "), ("\nprint(lessons_table)", "\n  chosen_lessons.write_text(json.dumps([kept, lessons_table], ensure_ascii=False), encoding=\"utf-8\")\nprint(lessons_table)"))),
("code", change(TRAIN.replace('"vitruvius_lora"', '"full_strength"'), ("learning_rate=2e-4", "learning_rate=PACE"))),
("code", """#@title 6. The two exams (long; every answer is saved as it goes)
import torch
from safetensors.torch import load_file, save_file
""" + ASK + """
def put_in(folder, strength):
    \"\"\"What he learned, at this strength. At 0 he is the untrained one.\"\"\"
    learned = load_file(folder / "adapter_model.safetensors")
    outcome = set_peft_model_state_dict(model, {k: v * strength if "lora_B" in k else v for k, v in learned.items()})
    if outcome.unexpected_keys: raise SystemExit("What he learned does not fit this model. Send this line to Opus: " + str(outcome.unexpected_keys[:2]))
from peft import set_peft_model_state_dict

def sit(name, tasks, answer):
    file = PLACE / f"{name}.jsonl"
    done = {json.loads(l)["id"] for l in file.read_text(encoding="utf-8").splitlines()} if file.exists() else set()
    for n, t in enumerate(tasks, 1):
        if t["id"] not in done:
            got = answer(t)
            with open(file, "a", encoding="utf-8") as f: f.write(json.dumps({"id": t["id"], "stopped": False, **got}, ensure_ascii=False) + "\\n")
        print(f"\\r{name.replace('_', ' ')}: {n} of {len(tasks)}", end="")
    print()

FastLanguageModel.for_inference(model)
HIM, TERTIUS = PLACE / "full_strength", PLACE.parent / "third_run/vitruvius_lora"
old_exam = lambda q: library.reply(ask, [], q["question"])
shop = lambda t: {"answer": library.once(ask(workshop_exam.prompt(t)))}
for name, strength in (("half", 0.5), ("full", 1)):
    put_in(HIM, strength)
    sit(f"workshop_{name}", workshop_exam.tasks(), shop)
    sit(f"exam_{name}", helpers.questions(), old_exam)
put_in(HIM, 0); sit("workshop_untrained", workshop_exam.tasks(), shop)
if (TERTIUS / "adapter_model.safetensors").exists(): put_in(TERTIUS, 1); sit("workshop_third", workshop_exam.tasks(), shop)
print("Both exams are done.")"""),
("code", """#@title 7. The marks, and whether he is crowned
import re, shutil
table, every, shop_marks = workshop_exam.report([("Untrained", PLACE / "workshop_untrained.jsonl"), ("Third run", PLACE / "workshop_third.jsonl"), ("Fifth, half strength", PLACE / "workshop_half.jsonl"), ("Fifth, full strength", PLACE / "workshop_full.jsonl")])
old = helpers.compare(PLACE / "report.md", "The fifth run of Vitruvius", [("Third run, with his library", PLACE.parent / "third_run/after.jsonl"), ("Fourth run, with his library", PLACE.parent / "fourth_run/after.jsonl"),
    ("Fifth, half strength", PLACE / "exam_half.jsonl"), ("Fifth, full strength", PLACE / "exam_full.jsonl")])
old_marks = {n: int(re.search(r"^Total: (\\d+)", helpers.marks(PLACE / f"exam_{n}.jsonl"), re.M)[1]) for n in ("half", "full")}
to_beat = max(v for n, v in shop_marks.items() if not n.startswith("Fifth"))
WHICH = max(("half", "full"), key=lambda n: (old_marks[n] > BEAT and shop_marks[f"Fifth, {n} strength"] > to_beat, old_marks[n] / 93 + shop_marks[f"Fifth, {n} strength"] / (2 * len(workshop_exam.tasks()))))
crowned = old_marks[WHICH] > BEAT and shop_marks[f"Fifth, {WHICH} strength"] > to_beat
STRENGTH = {"half": 0.5, "full": 1}[WHICH]
verdict = (f"**Ave, Quinte!** At {WHICH} strength he earns {old_marks[WHICH]} of 93 in the old exam (to beat: {BEAT}) and {shop_marks[f'Fifth, {WHICH} strength']} in the workshop (to beat: {to_beat}). He is crowned." if crowned else
           f"**Not crowned.** His better self, at {WHICH} strength, earns {old_marks[WHICH]} of 93 in the old exam (he needs more than {BEAT}) and {shop_marks[f'Fifth, {WHICH} strength']} in the workshop (he needs more than {to_beat}). The other notebooks go on with Tertius.")
head, answers = (PLACE / "report.md").read_text(encoding="utf-8").split("## Every answer", 1)
losses = json.loads((PLACE / "losses.json").read_text()) if (PLACE / "losses.json").exists() else []
(PLACE / "report.md").write_text(head.replace("## Marks", verdict + "\\n\\n## The workshop\\n\\n" + table + "\\n\\n## The old exam", 1) + "## Lessons\\n\\n" + lessons_table
    + "\\n\\nLoss, from first to last: " + ", ".join(f"{x:.2f}" for x in losses[::max(1, len(losses) // 12)]) + "\\n\\n## Every answer in the workshop\\n\\n" + every + "\\n\\n## Every answer in the old exam" + answers, encoding="utf-8")
print(old + "\\n\\nThe workshop\\n" + table + "\\n\\n" + verdict.replace("**", ""))

put_in(HIM, STRENGTH)
crown = PLACE / "vitruvius_lora"
if crowned:                               # only now do the other notebooks find him, at the strength that won
    crown.mkdir(exist_ok=True)
    for f in HIM.iterdir():
        if f.is_file() and f.name != "adapter_model.safetensors": shutil.copy(f, crown / f.name)
    save_file({k: (v * STRENGTH if "lora_B" in k else v).contiguous() for k, v in load_file(HIM / "adapter_model.safetensors").items()}, crown / "adapter_model.safetensors", metadata={"format": "pt"})
    shutil.copy(PLACE / f"exam_{WHICH}.jsonl", PLACE / "after.jsonl")
elif crown.exists(): shutil.rmtree(crown)          # made by this box alone, on an earlier press
print("\\nThe whole report, with every answer:", PLACE / "report.md")"""),
("code", TALK.replace("#@title 7.", "#@title 8.")),
]


if __name__ == "__main__":
    path = Path(__file__).with_name("fifth_run.ipynb")
    path.write_text(json.dumps(make_notebook.notebook(CELLS), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Wrote", path.name, "with", len(CELLS), "cells")

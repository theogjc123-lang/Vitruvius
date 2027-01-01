"""Write colab/third_run.ipynb.    python3 colab/make_third_notebook.py
The same as the second run, except that every lesson is learned with the library's notes beside it."""
import json
from pathlib import Path
import make_notebook


def change(text, *pairs):
    for old, new in pairs:
        if text.count(old) != 1: raise SystemExit("Not found once: " + old)
        text = text.replace(old, new)
    return text


_, INSTALL, SETTINGS, LOAD, MEASURE, EXAM, TRAIN, REPORT, _ = [text for _, text in make_notebook.CELLS]

CELLS = [
("text", """# Vitruvius, the third run: he learns to use his library

**What to do:** in the menu, choose **Runtime, then Run all**. Choose *Run anyway* when Google warns you, then allow Google Drive, with the same Google account as before.

Keep this page open and the screen awake. If Google stops it, open it again and choose *Run all*: it goes on from the last saved point.

What is new:
- He learns with his library open. Beside almost every lesson lie the same notes that he gets when you talk with him.
- New lessons: scripts with one fault to mend, sums, what he does not know, and honest words about what he has not tested.
- Far fewer lessons of plain numbers. The library keeps those better.

Your present Vitruvius is not touched. This one is saved beside him, in `Vitruvius/third_run`."""),
("code", INSTALL),
("code", change(SETTINGS,
    ('AT_MOST = {"maps_v1": 25}      # only so many lessons from this file, or he answers everything with a map',
     'AT_MOST = {"maps_v1": 25, "vitruvius_v1": 150, "costs_v1": 60, "denials_v1": 90, "mending_v1": 90, "features_v1": 0, "plan_v1": 0, "part_v1": 0, "mending_v3": 0, "giant_v1": 0, "part_v2": 0, "mending_v4": 0, "giant_v2": 0, "part_v3": 0, "doctor_v1": 0, "whole_v1": 0}   # only so many lessons from these files'),
    ('TWICE = ["talk_v1"]            # these count double\n', ''),
    ("import helpers\n", "import helpers, library, class_notes\n"),
    ("Vitruvius/second_run", "Vitruvius/third_run"), ("/content/second_run", "/content/third_run"),
    ('EARLIER = PLACE.parent / "first_run"\nif (EARLIER / "before.jsonl").exists() and not (PLACE / "before.jsonl").exists():\n    (PLACE / "before.jsonl").write_bytes((EARLIER / "before.jsonl").read_bytes())   # the same model, so the same first exam\n',
     'SECOND = PLACE.parent / "second_run"\n'))),
("code", LOAD),
("code", change(MEASURE,
    ("    return train_on_responses_only(trainer, ", "    trainer = train_on_responses_only(trainer, "),
    ("   # he learns from the answers only", """   # he learns from the answers only
    if len(trainer.train_dataset) != len(lessons): raise SystemExit("Some lessons were lost. Stopped before training.")
    once = [x["file"] in class_notes.LAST_ONLY for x in lessons]      # there the first answer is wrong on purpose, so only the last is learned
    trainer.train_dataset = trainer.train_dataset.map(lambda row, i: {"labels": class_notes.only_the_last(row["labels"]) if once[i] else list(row["labels"])}, with_indices=True)
    return trainer"""),
    ("kept, aside = helpers.balance(kept, AT_MOST, TWICE)", """print("Laying the library's notes beside the lessons (a few minutes) ...")
kept, disagree = class_notes.lay_out_all(kept, count, LONGEST)
kept, aside = class_notes.choose(kept, AT_MOST)
aside += disagree
print(sum(x["notes"] > 0 for x in kept), "of", len(kept), "lessons have notes beside them.")"""))),
("code", change(TRAIN, ("#@title 6. Train", "#@title 5. Train"),
    ("if finished:", 'finished = (PLACE / "vitruvius_lora" / "adapter_config.json").exists()\nif finished:'))),
("code", """#@title 6. The exam with the library open, and the report
from transformers import StoppingCriteria, StoppingCriteriaList, TextStreamer
class InCircles(StoppingCriteria):          # he stops as soon as he begins to repeat himself
    def __init__(self, start): self.start = start
    def __call__(self, ids, scores, **kw):
        if (ids.shape[1] - self.start) % 48: return False
        said = tokenizer.decode(ids[0][self.start:], skip_special_tokens=True).strip()
        return library.once(said) != said
def ask(messages, most=1500, aloud=False):
    inputs = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, return_tensors="pt", return_dict=True).to(model.device)
    room = TRY[0] - inputs["input_ids"].shape[1]
    if room < 200: return ""          # no room left for an answer
    with torch.no_grad():
        out = model.generate(**inputs, max_new_tokens=min(most, room), do_sample=False, use_cache=True, pad_token_id=tokenizer.pad_token_id, stopping_criteria=StoppingCriteriaList([InCircles(inputs["input_ids"].shape[1])]),
                             streamer=TextStreamer(tokenizer, skip_prompt=True, skip_special_tokens=True) if aloud else None)
    return tokenizer.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True).strip()

FastLanguageModel.for_inference(model)
file = PLACE / "after.jsonl"
done = {json.loads(l)["id"] for l in file.read_text(encoding="utf-8").splitlines()} if file.exists() else set()
todo = [q for q in helpers.questions() if q["id"] not in done]
for n, q in enumerate(todo, 1):
    got = library.reply(ask, [], q["question"])
    with open(file, "a", encoding="utf-8") as f: f.write(json.dumps({"id": q["id"], "stopped": False, **got}, ensure_ascii=False) + "\\n")
    print(f"\\r{len(done) + n} of {len(done) + len(todo)}", end="")
print()
print(helpers.compare(PLACE / "report.md", "The third run of Vitruvius",
    [("Untrained, from memory", SECOND / "before.jsonl"), ("Second run, from memory", SECOND / "after.jsonl"),
     ("Second run, with his library", PLACE.parent / "library/after_1.jsonl"), ("Third run, with his library", file)]))
print("The whole report, with every answer:", PLACE / "report.md")"""),
("code", """#@title 7. Talk to him. Write, then press the round button on the left
question = "Hello, Vitruvius! How are you today?" #@param {type:"string"}
start_afresh = False #@param {type:"boolean"}
if start_afresh or "talk" not in globals(): talk = []
def aloud(messages):
    if len(messages) > 2 and messages[-1]["content"].startswith("Our checker read this"): print("\\n--- Our checker found a fault. He writes it again: ---\\n")
    return ask(messages, aloud=True)
print("He is thinking. A map can take several minutes. Do not press the button again: that stops him.\\n")
try: got = library.reply(aloud, talk[-6:], question)       # he remembers the last three exchanges
except KeyboardInterrupt: raise SystemExit("\\nHe was stopped before he had finished. Press the button once to ask again.")
talk += [{"role": "user", "content": question}, {"role": "assistant", "content": got["answer"]}]
if got["mended"]: print("\\n--- His best answer: ---\\n\\n" + got["answer"])
if got["taken_out"]: print("\\n---\\nOur checker took out lines that do nothing where he put them: " + "; ".join(got["taken_out"]))
if got["faults"]: print("\\n---\\nOur checker still finds:\\n" + "\\n".join("- " + f for f in got["faults"]))
with open(PLACE / "conversations.md", "a", encoding="utf-8") as f: f.write(f"**You:** {question}\\n\\n**Vitruvius:** {got['answer']}\\n\\n---\\n\\n")"""),
]


if __name__ == "__main__":
    path = Path(__file__).with_name("third_run.ipynb")
    path.write_text(json.dumps(make_notebook.notebook(CELLS), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Wrote", path.name, "with", len(CELLS), "cells")

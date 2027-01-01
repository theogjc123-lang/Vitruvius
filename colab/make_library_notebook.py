"""Write colab/vitruvius.ipynb: talk with the trained Vitruvius, with his library open.    python3 colab/make_library_notebook.py"""
import json
from pathlib import Path
import make_notebook

INSTALL, LOAD = make_notebook.CELLS[1], make_notebook.CELLS[3]
CELLS = [
("text", """# Vitruvius and his library

Here you talk with the Vitruvius you have trained. Nothing is trained on this page.

What is new: before he answers, a program looks up the names, prices and examples that your question needs, and lays them before him. After he answers, our checkers read his work. If they find a fault, he mends it, at most twice.

**What to do:** choose **Runtime, then Run all**, and allow Google Drive as before. Box 4 sets him the exam once, with the library open, and that takes a while. Every answer is saved, so it goes on where it stopped. After that, **box 5 is for talking**.

If you would rather talk at once, take the tick out of box 4 first."""),
INSTALL,
("code", """#@title 2. Find the trained Vitruvius and his library
MODEL = "unsloth/Qwen2.5-Coder-7B-Instruct"
RUN = "the best"    # or the name of a folder in Drive, such as "second_run"
TRY = [12288]         # tokens he can hold at once: notes, conversation and answer together

import json, os, sys
from pathlib import Path
import torch
if not torch.cuda.is_available():
    raise SystemExit("No GPU. Choose Runtime, Change runtime type, T4 GPU, Save. Then Run all again.")
print("Computer:", torch.cuda.get_device_name(0))

if not Path("Vitruvius").exists():
    !git clone -q --depth 1 https://github.com/theogjc123-lang/Vitruvius.git
sys.path.insert(0, "Vitruvius/colab")
import helpers, library

from google.colab import drive
drive.mount("/content/drive")
DRIVE = Path("/content/drive/MyDrive/Vitruvius")
if RUN == "the best":
    RUN = next((r for r in ("seventh_run", "sixth_run", "fifth_run", "third_run", "fourth_run", "second_run") if (DRIVE / r / "vitruvius_lora/adapter_model.safetensors").exists()), "second_run")
TRAINED = DRIVE / RUN / "vitruvius_lora"
if not (TRAINED / "adapter_model.safetensors").exists():
    raise SystemExit(f"I do not find the trained Vitruvius in {TRAINED}. Is this the Google account you trained him with?")
PLACE = DRIVE / "library"
PLACE.mkdir(parents=True, exist_ok=True)
print("Found him:", RUN + ". Results go to", PLACE)"""),
("code", LOAD[1].replace("#@title 3. Load the model (a few minutes)", "#@title 3. Wake him (a few minutes)") + """

# The layers above are empty. Now what he learned is put into them.
from safetensors.torch import load_file
from peft import set_peft_model_state_dict
learned = load_file(TRAINED / "adapter_model.safetensors")
outcome = set_peft_model_state_dict(model, learned)
if outcome.unexpected_keys: raise SystemExit("What he learned does not fit this model. Send this line to Opus: " + str(outcome.unexpected_keys[:2]))
FastLanguageModel.for_inference(model)
print(len(learned), "pieces of learning are in place.")

from transformers import StoppingCriteria, StoppingCriteriaList, TextStreamer
class InCircles(StoppingCriteria):          # he stops as soon as he begins to repeat himself
    def __init__(self, start): self.start = start
    def __call__(self, ids, scores, **kw):
        if (ids.shape[1] - self.start) % 48: return False
        said = tokenizer.decode(ids[0][self.start:], skip_special_tokens=True).strip()
        return library.once(said) != said
def ask(messages, most=6000, aloud=False):          # room for a whole map
    inputs = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, return_tensors="pt", return_dict=True).to(model.device)
    room = TRY[0] - inputs["input_ids"].shape[1]
    if room < 200: return ""          # no room left for an answer
    with torch.no_grad():
        out = model.generate(**inputs, max_new_tokens=min(most, room), do_sample=False, use_cache=True, pad_token_id=tokenizer.pad_token_id, stopping_criteria=StoppingCriteriaList([InCircles(inputs["input_ids"].shape[1])]),
                             streamer=TextStreamer(tokenizer, skip_prompt=True, skip_special_tokens=True) if aloud else None)
    return tokenizer.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True).strip()"""),
("code", """#@title 4. The exam with the library open (once; it is saved as it goes)
sit_the_exam = True #@param {type:"boolean"}
file = PLACE / f"after_{library.VERSION}.jsonl" if RUN == "second_run" else DRIVE / RUN / "after.jsonl"      # the later ones have already sat it
done = {json.loads(l)["id"] for l in file.read_text(encoding="utf-8").splitlines()} if file.exists() else set()
todo = [q for q in helpers.questions() if q["id"] not in done]
if sit_the_exam:
    for n, q in enumerate(todo, 1):
        got = library.reply(ask, [], q["question"])
        with open(file, "a", encoding="utf-8") as f: f.write(json.dumps({"id": q["id"], "stopped": False, **got}, ensure_ascii=False) + "\\n")
        print(f"\\r{len(done) + n} of {len(done) + len(todo)}", end="")
    print()
    print(helpers.compare(PLACE / f"report_{library.VERSION}.md", "Vitruvius with his library",
        [("Untrained", DRIVE / "second_run/before.jsonl"), ("Second run, from memory", DRIVE / "second_run/after.jsonl"),
         ("Second run, with his library", PLACE / "after_1.jsonl")] + ([(RUN.replace("_", " ").capitalize() + ", with his library", file)] if RUN != "second_run" else [])))
    print("The whole report, with every answer:", PLACE / f"report_{library.VERSION}.md")
else: print("Left for another day.")"""),
("code", """#@title 5. Talk to him. Write, then press the round button on the left
question = "Hello, Vitruvius! How are you today?" #@param {type:"string"}
start_afresh = False #@param {type:"boolean"}
show_the_notes = False #@param {type:"boolean"}
if start_afresh or "talk" not in globals(): talk = []
def aloud(messages):
    if len(messages) > 2 and messages[-1]["content"].startswith("Our checker read this"): print("\\n--- Our checker found a fault. He writes it again: ---\\n")
    return ask(messages, aloud=True)
print("He is thinking. A map can take several minutes. Do not press the button again: that stops him.\\n")
try: got = library.reply(aloud, talk[-6:], question)       # he remembers the last three exchanges
except KeyboardInterrupt: raise SystemExit("\\nHe was stopped before he had finished. Press the button once to ask again.")
talk += [{"role": "user", "content": question}, {"role": "assistant", "content": got["answer"]}]
if got["mended"] or got.get("withheld"): print("\\n--- " + ("Not finished, so it is not given: ---" if got.get("withheld") else "His best answer: ---") + "\\n\\n" + got["answer"])
file = library.keep_map(got["answer"], PLACE / "maps")
if file: print("\\n---\\nThe whole map, signed, is saved in your Drive:", file)
if got["taken_out"]: print("\\n---\\nOur checker took out lines that do nothing where he put them: " + "; ".join(got["taken_out"]))
if got["faults"]: print("\\n---\\nOur checker still finds:\\n" + "\\n".join("- " + f for f in got["faults"]))
elif got["mended"]: print("\\n---\\nOur checker finds no more faults.")
if show_the_notes: print("\\n---\\nWhat lay before him:\\n\\n" + (got["notes"] or "Nothing: this was only talk."))
with open(PLACE / "conversations.md", "a", encoding="utf-8") as f: f.write(f"**You:** {question}\\n\\n**Vitruvius:** {got['answer']}\\n\\n---\\n\\n")"""),
]


if __name__ == "__main__":
    path = Path(__file__).with_name("vitruvius.ipynb")
    path.write_text(json.dumps(make_notebook.notebook(CELLS), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Wrote", path.name, "with", len(CELLS), "cells")

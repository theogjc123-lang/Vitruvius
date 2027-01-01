"""Write colab/second_run.ipynb.    python3 colab/make_notebook.py
first_run.ipynb is kept as it was used on 30 December 2026.
The install and training cells follow Unsloth's own notebook, Qwen2.5_Coder_(14B)-Conversational (December 2026)."""
import json
from pathlib import Path

CELLS = [
("text", """# Vitruvius, the second run

This page trains a small copy of Vitruvius on a free Google computer, and examines him before and after.

**What to do:** in the menu, choose **Runtime, then Run all**. Google asks two things:
1. A warning that this notebook comes from GitHub. Choose *Run anyway*.
2. Permission to use your Google Drive. The results are kept there, in a folder named `Vitruvius`. If you refuse, it still runs, but everything is lost when the page closes.

Keep this page open and the screen awake. If Google stops it, open it again and choose *Run all*: it goes on from the last saved point.

What is new: lessons on conversation, on saying "that does not exist", and on prices; fewer maps; and he reads everything twice, so this run takes longer than the first.

Box 4 measures how long a lesson this computer can carry. Whatever is longer is left out whole, never cut. At 12,288 tokens he would read 11 of our 12 projects; at 4,096 only one."""),
("code", """#@title 1. Install (a few minutes)
%%capture
!pip install sentencepiece protobuf "datasets==4.3.0" "huggingface_hub>=0.34.0" hf_transfer
!pip install --no-deps unsloth_zoo bitsandbytes accelerate peft trl triton unsloth
!unsloth install-kernels
!pip install --no-deps --upgrade "torchao>=0.16.0"
!pip install transformers==4.57.6
!pip install --no-deps trl==0.22.2"""),
("code", """#@title 2. Settings, lessons and a place for the results
MODEL = "unsloth/Qwen2.5-Coder-7B-Instruct"   # 7 billion numbers, good at code, free to use
TRY = [12288, 10240, 8192, 6144, 4096]   # tokens: box 4 finds the longest lesson this computer can carry
TIMES = 2             # how often he reads every lesson
SAVE_EVERY = 25       # steps between two saved points
AT_MOST = {"maps_v1": 25}      # only so many lessons from this file, or he answers everything with a map
TWICE = ["talk_v1"]            # these count double

import json, os, sys
from pathlib import Path
import torch
if not torch.cuda.is_available():
    raise SystemExit("No GPU. Choose Runtime, Change runtime type, T4 GPU, Save. Then Run all again.")
print("Computer:", torch.cuda.get_device_name(0))

if not Path("Vitruvius").exists():
    !git clone -q --depth 1 https://github.com/theogjc123-lang/Vitruvius.git
sys.path.insert(0, "Vitruvius/colab")
import helpers

WITHOUT_DRIVE = False   # True: work all the same, and lose everything when this page closes
try:
    from google.colab import drive
    drive.mount("/content/drive")
    PLACE = Path("/content/drive/MyDrive/Vitruvius/second_run")
except Exception as problem:
    if not WITHOUT_DRIVE: raise SystemExit(f"Google Drive did not open ({problem}), so nothing would be kept. Run this box again and allow everything that Google asks for.")
    PLACE = Path("/content/second_run")
    print("Without Google Drive. The results are lost when this page closes.", problem)
PLACE.mkdir(parents=True, exist_ok=True)
EARLIER = PLACE.parent / "first_run"
if (EARLIER / "before.jsonl").exists() and not (PLACE / "before.jsonl").exists():
    (PLACE / "before.jsonl").write_bytes((EARLIER / "before.jsonl").read_bytes())   # the same model, so the same first exam
print("Results go to", PLACE)"""),
("code", """#@title 3. Load the model (a few minutes)
from unsloth import FastLanguageModel
from unsloth.chat_templates import get_chat_template, train_on_responses_only

model, tokenizer = FastLanguageModel.from_pretrained(model_name=MODEL, max_seq_length=TRY[0], dtype=None, load_in_4bit=True)
tokenizer = get_chat_template(tokenizer, chat_template="qwen-2.5")
model = FastLanguageModel.get_peft_model(
    model, r=16, lora_alpha=16, lora_dropout=0, bias="none",
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
    use_gradient_checkpointing="unsloth", random_state=3407)"""),
("code", """#@title 4. Find how long a lesson can be, then choose the lessons
import gc
from datasets import Dataset
from transformers import DataCollatorForSeq2Seq
from trl import SFTConfig, SFTTrainer

as_text = lambda talk: tokenizer.apply_chat_template(talk, tokenize=False, add_generation_prompt=False).rstrip("\\n")
count = lambda talk: len(tokenizer(as_text(talk), add_special_tokens=False)["input_ids"])
everything, _ = helpers.choose_lessons(count, 10**9)

def make_trainer(lessons, longest, **settings):
    trainer = SFTTrainer(
        model=model, processing_class=tokenizer, train_dataset=Dataset.from_list([{"text": as_text(x["conversations"])} for x in lessons]),
        data_collator=DataCollatorForSeq2Seq(tokenizer=tokenizer),
        args=SFTConfig(
            dataset_text_field="text", packing=False,
            max_length=longest,       # without this line the usual limit is 1,024 tokens
            per_device_train_batch_size=1, optim="adamw_8bit", weight_decay=0.001, lr_scheduler_type="linear", seed=3407, report_to="none", **settings))
    return train_on_responses_only(trainer, instruction_part="<|im_start|>user\\n", response_part="<|im_start|>assistant\\n")   # he learns from the answers only

def fits(longest):
    \"\"\"One real step on the longest lesson of that length. The learning rate is 0, so nothing is learned from it.\"\"\"
    lesson = max((x for x in everything if x["tokens"] <= longest), key=lambda x: x["tokens"])
    torch.cuda.reset_peak_memory_stats()
    try:
        FastLanguageModel.for_training(model)
        make_trainer([lesson], longest, learning_rate=0.0, max_steps=1, save_strategy="no", output_dir="/tmp/measure").train()
        used = torch.cuda.max_memory_allocated() / torch.cuda.get_device_properties(0).total_memory
        good = used < 0.9             # leave some room, for memory grows untidy in a long run
    except torch.OutOfMemoryError:
        used, good = 1, False
    model.zero_grad(set_to_none=True)
    print(f"Lessons of {lesson['tokens']} tokens: {used:.0%} of the memory.", "They fit." if good else "Too much.")
    return good

chosen = PLACE / "longest.json"       # kept, so that an interrupted run goes on with the same lessons
if chosen.exists():
    LONGEST = json.loads(chosen.read_text())
elif any((PLACE / "saved_points").glob("checkpoint-*")) or (PLACE / "vitruvius_lora").exists():
    LONGEST = 4096                    # begun before this box could measure
else:
    for LONGEST in TRY:
        good = fits(LONGEST)
        gc.collect(); torch.cuda.empty_cache()
        if good: break
    else: raise SystemExit("Even the shortest length does not fit. Choose Runtime, Restart session and run all.")
    chosen.write_text(json.dumps(LONGEST))
print("Longest lesson:", LONGEST, "tokens")

kept = [x for x in everything if x["tokens"] <= LONGEST]
left_out = [x for x in everything if x["tokens"] > LONGEST]
print(len(left_out), "lessons are too long and are left out whole.")
kept, aside = helpers.balance(kept, AT_MOST, TWICE)
lessons_table = helpers.table(kept, left_out + aside).replace("Too long", "Not used")
print(lessons_table)"""),
("code", """#@title 5. The exam before training
def ask(question, most=1000):
    inputs = tokenizer.apply_chat_template([{"role": "system", "content": helpers.SYSTEM}, {"role": "user", "content": question}],
                                           tokenize=True, add_generation_prompt=True, return_tensors="pt", return_dict=True).to(model.device)
    with torch.no_grad():
        out = model.generate(**inputs, max_new_tokens=most, do_sample=False, use_cache=True, pad_token_id=tokenizer.pad_token_id)
    new = out[0][inputs["input_ids"].shape[1]:]
    return {"answer": tokenizer.decode(new, skip_special_tokens=True).strip(), "stopped": len(new) >= most}

def sit_exam(name):
    \"\"\"Each answer is saved at once, so an interrupted exam goes on where it stopped.\"\"\"
    file = PLACE / name
    done = {json.loads(l)["id"] for l in file.read_text(encoding="utf-8").splitlines()} if file.exists() else set()
    FastLanguageModel.for_inference(model)
    todo = [q for q in helpers.questions() if q["id"] not in done]
    for n, q in enumerate(todo, 1):
        with open(file, "a", encoding="utf-8") as f: f.write(json.dumps({"id": q["id"], **ask(q["question"])}, ensure_ascii=False) + "\\n")
        print(f"\\r{name}: {len(done) + n} of {len(done) + len(todo)}", end="")
    print()

finished = (PLACE / "vitruvius_lora" / "adapter_config.json").exists()
if not (PLACE / "before.jsonl").exists() and finished: raise SystemExit("before.jsonl is missing from " + str(PLACE))
sit_exam("before.jsonl")          # the training layers still do nothing, so this is the model as it came
print(helpers.marks(PLACE / "before.jsonl").splitlines()[-1])"""),
("code", """#@title 6. Train (the long part; a bar shows the time that is left)
if finished:
    print("Already trained. The saved result is loaded.")
    from safetensors.torch import load_file
    from peft import set_peft_model_state_dict
    set_peft_model_state_dict(model, load_file(PLACE / "vitruvius_lora" / "adapter_model.safetensors"))
else:
    FastLanguageModel.for_training(model)
    trainer = make_trainer(
        kept, LONGEST, learning_rate=2e-4, num_train_epochs=TIMES, gradient_accumulation_steps=8, warmup_steps=5, logging_steps=5,
        save_strategy="steps", save_steps=SAVE_EVERY, save_total_limit=2, output_dir=str(PLACE / "saved_points"))
    # Nothing may be cut: every lesson must still have its full length and its closing mark.
    end = tokenizer.convert_tokens_to_ids("<|im_end|>")
    sizes = sorted(len(row) for row in trainer.train_dataset["input_ids"])
    whole = all(end in row[-3:] for row in trainer.train_dataset["input_ids"])
    if len(sizes) != len(kept) or not whole or sum(sizes) < sum(x["tokens"] for x in kept):
        raise SystemExit("Some lessons were cut or lost. Stopped before training.")
    print(f"{len(sizes)} lessons, all whole. The longest has {sizes[-1]} tokens.")

    try:
        trainer.train(resume_from_checkpoint=helpers.last_saved_point(PLACE / "saved_points"))
    except torch.OutOfMemoryError:
        shorter = [n for n in TRY if n < LONGEST]
        if shorter: chosen.write_text(json.dumps(shorter[0]))
        raise SystemExit("The memory ran full. Shorter lessons will be used now. Choose Runtime, Restart session and run all: it goes on from the last saved point.")
    losses = [x["loss"] for x in trainer.state.log_history if "loss" in x]
    (PLACE / "losses.json").write_text(json.dumps(losses))
    model.save_pretrained(str(PLACE / "vitruvius_lora"))
    tokenizer.save_pretrained(str(PLACE / "vitruvius_lora"))
    print("Saved in", PLACE / "vitruvius_lora")"""),
("code", """#@title 7. The exam after training, and the report
sit_exam("after.jsonl")
losses = json.loads((PLACE / "losses.json").read_text())
print(helpers.write_report(PLACE, f"Model {MODEL}, lessons up to {LONGEST} tokens, read {TIMES} time(s).", lessons_table, losses, "The second run of Vitruvius", EARLIER))
print("The whole report, with every answer:", PLACE / "report.md")"""),
("code", """#@title 8. Talk to him. Write a question, then press the round button on the left
question = "Hello, Vitruvius! How are you today?" #@param {type:"string"}
print(ask(question, 1200)["answer"])"""),
]


def notebook(made_of=None):
    cells = []
    for kind, text in made_of or CELLS:
        lines = text.splitlines(keepends=True)
        if kind == "text": cells.append({"cell_type": "markdown", "metadata": {}, "source": lines})
        else: cells.append({"cell_type": "code", "metadata": {"cellView": "form"}, "execution_count": None, "outputs": [], "source": lines})
    return {"nbformat": 4, "nbformat_minor": 0, "cells": cells, "metadata": {
        "accelerator": "GPU", "colab": {"provenance": [], "gpuType": "T4"}, "kernelspec": {"name": "python3", "display_name": "Python 3"}}}


if __name__ == "__main__":
    path = Path(__file__).with_name("second_run.ipynb")
    path.write_text(json.dumps(notebook(), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Wrote", path.name, "with", len(CELLS), "cells")

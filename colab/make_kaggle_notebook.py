"""Write colab/seventh_run_kaggle.ipynb: Septimus on Kaggle.    python3 colab/make_kaggle_notebook.py
The same lessons, the same training and the same exams as in seventh_run.ipynb. Different are only the place where things are kept, and a clock: he stops by himself before Kaggle would stop him."""
import json
from pathlib import Path
import make_notebook, make_seventh_notebook as seventh

change = seventh.change
_, _, SETTINGS, LOAD, MEASURE, TRAIN, EXAM, MARKS, _ = [text for _, text in seventh.CELLS]
def only_if(name, otherwise, code):
    """The box does its work only when the one before it has finished"""
    title, body = code.split("\n", 1); return f"{title}\nif not {name}: print({otherwise!r})\nelse:\n" + "\n".join("    " + l if l.strip() else l for l in body.split("\n"))


INSTALL = """%%capture
# 1. Install (a few minutes). Kaggle wants the line with %% at the very top.
!pip install unsloth "sentencepiece<0.2.3"
!unsloth install-kernels xformers
!pip install --no-deps --upgrade "torchao>=0.16.0"
!pip install transformers==4.57.6
!pip install --no-deps trl==0.22.2"""
GUARD = '''# A crash kills the whole notebook without a word. So the tools are tried in a separate process first, and a diary is kept.
import faulthandler, shutil, subprocess, threading
if not shutil.which("nvidia-smi") or subprocess.run(["nvidia-smi", "-L"], capture_output=True).returncode: raise SystemExit("No GPU. In the settings of the notebook choose Accelerator, GPU T4 x2. Then save and run all again.")
os.environ["UNSLOTH_BLOCK_COMPILE"] = "0"          # the newest speed trick of Unsloth; the kernel died right after it was switched on
TRIAL = """
from unsloth import FastLanguageModel
import torch
from datasets import Dataset
from trl import SFTConfig, SFTTrainer
print("torch", torch.__version__, torch.cuda.get_device_name(0), flush=True)
model, tok = FastLanguageModel.from_pretrained("unsloth/Qwen2.5-Coder-0.5B-Instruct", max_seq_length=12288, dtype=None, load_in_4bit=True)
model = FastLanguageModel.get_peft_model(model, r=16, lora_alpha=16, target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"], use_gradient_checkpointing="unsloth")
FastLanguageModel.for_training(model)
SFTTrainer(model=model, processing_class=tok, train_dataset=Dataset.from_list([{"text": "salve " * 11000}]), args=SFTConfig(dataset_text_field="text", packing=False, max_length=12288, per_device_train_batch_size=1, optim="adamw_8bit", max_steps=1, save_strategy="no", report_to="none", output_dir="/tmp/trial")).train()
print("ONE STEP DONE", flush=True)
"""
def tools_work():          # one real step of training on his little sister, as long as his longest lesson
    print("Trying the tools (a few minutes) ...", flush=True)
    try: r = subprocess.run([sys.executable, "-X", "faulthandler", "-c", TRIAL], capture_output=True, text=True, timeout=1200)
    except subprocess.TimeoutExpired: print("The trial did not end in twenty minutes."); return False
    good = r.returncode == 0 and "ONE STEP DONE" in r.stdout
    print("The tools work: one real step of training is done." if good else f"The trial failed with {r.returncode}:\\\\n" + r.stdout[-700:] + r.stderr[-3000:], flush=True); return good
if not tools_work():
    print("Once more, without any compiling ..."); os.environ["UNSLOTH_COMPILE_DISABLE"] = "1"
    if not tools_work():
        print("Once more, without xformers as well. He can work without it ...")
        subprocess.run([sys.executable, "-m", "pip", "uninstall", "-y", "-q", "xformers", "mslk"])
        if not tools_work(): raise SystemExit("The tools do not work on this computer. Nothing was trained. Send the lines above to Opus.")
DIARY = open("/kaggle/working/DIARY.txt", "a", buffering=1); faulthandler.enable(DIARY)
def watch(every=20):          # if the kernel dies all the same, the last lines tell how full the memory was
    for n in range(10 ** 6):
        free = dict(l.split(":") for l in open("/proc/meminfo")); total, left = (int(free[k].split()[0]) / 1e6 for k in ("MemTotal", "MemAvailable"))
        card = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader"], capture_output=True, text=True).stdout.split("\\n")[0]
        line = f"{time.strftime('%H:%M:%S')} memory {total - left:.1f} of {total:.1f} GB, card {card}"; DIARY.write(line + "\\n")
        if n % 30 == 0 or left < total / 10: print(line, flush=True)
        time.sleep(every)
threading.Thread(target=watch, daemon=True).start()
'''.replace("\\\\n", "\\n")
a = SETTINGS.index("WITHOUT_DRIVE = ")
PLACE = '''# Kaggle keeps what lies in /kaggle/working. What an earlier sitting left comes back through "Add Input".
import shutil
PLACE = Path("/kaggle/working/seventh_run")
def how_far(folder):
    point = helpers.last_saved_point(folder / "saved_points"); answers = sum(f.read_bytes().count(b"\\n") for p in ("exam_*", "new_*", "whole_*", "workshop_*") for f in folder.glob(p + ".jsonl"))
    return (folder / "full_strength" / "adapter_config.json").exists(), int(point.split("-")[-1]) if point else 0, answers
earlier = sorted({f.parent for f in Path("/kaggle/input").rglob("longest.json") if f.parent.name == "seventh_run"}, key=how_far)
if not PLACE.exists() and earlier: print("An earlier sitting is found. Copying it ..."); shutil.copytree(earlier[-1], PLACE, copy_function=shutil.copyfile)
if SITTING > 1 and not (PLACE / "longest.json").exists():
    raise SystemExit("SITTING is not 1, but I do not find the earlier sitting. Choose Add Input, then the output of this notebook, and save again. Nothing was trained, and nothing is lost.")
PLACE.mkdir(parents=True, exist_ok=True)
done, step, answers = how_far(PLACE)
print("So far:", "trained to the end," if done else f"step {step} of his training,", answers, "answers in the exams.")
print(f"He stops by himself after {HOURS} hours and keeps his place.")'''
SETTINGS = change(SETTINGS[:a] + PLACE, ('TIMES = 1 ', 'SITTING = 1           # write 2 the second time, 3 the third time\nHOURS = 8.5           # he stops by himself after so many hours. Kaggle stops everything after 9 or 12\nTIMES = 1 '), ("import json, os, sys\n", 'import json, os, sys, time\nfrom importlib import util\nif not util.find_spec("unsloth") or not util.find_spec("trl"): raise SystemExit("Box 1 could not install what he needs. Is Internet switched on in the settings of this notebook? Nothing was trained.")\nos.environ["CUDA_VISIBLE_DEVICES"] = "0"      # Kaggle gives two cards, and he needs one\nEND = time.time() + HOURS * 3600; TRAINED = EXAMINED = False\n'),
    ('"No GPU. Choose Runtime, Change runtime type, T4 GPU, Save. Then Run all again."', '"No GPU. In the settings of the notebook choose Accelerator, GPU T4 x2. Then save and run all again."'),
    ('if not Path("Vitruvius").exists():', 'if not Path("/tmp/Vitruvius").exists():'), ("https://github.com/theogjc123-lang/Vitruvius.git\n", "https://github.com/theogjc123-lang/Vitruvius.git /tmp/Vitruvius\n"), ('sys.path[:0] = ["Vitruvius/colab", "Vitruvius/scripts"]', 'sys.path[:0] = ["/tmp/Vitruvius/colab", "/tmp/Vitruvius/scripts"]'))
SETTINGS = change(SETTINGS, ("import torch\n", GUARD + "import torch\n"))
TRAIN = change(TRAIN, ('    try:\n        trainer.train(', '''    from transformers import TrainerCallback
    class Clock(TrainerCallback):          # before Kaggle stops him, he saves his place and stops by himself
        def on_step_end(self, args, state, control, **kw):
            if time.time() > END: control.should_save = control.should_training_stop = True
            return control
    trainer.add_callback(Clock())
    try:
        trainer.train('''),
    ('    except torch.OutOfMemoryError:\n', '        TRAINED = trainer.state.global_step >= trainer.state.max_steps\n    except torch.OutOfMemoryError:\n'),
    ('        raise SystemExit("The memory ran full. Shorter lessons will be used now. Choose Runtime, Restart session and run all: it goes on from the last saved point.")\n    losses', '''        print("The memory ran full. Shorter lessons will be used in the next sitting. It goes on from the last saved point.")
    if not TRAINED: print(f"He stands at step {trainer.state.global_step} of {trainer.state.max_steps}, and his place is kept.")
    else:
      losses'''), ('    (PLACE / "losses.json")', '      (PLACE / "losses.json")'), ('    model.save_pretrained(', '      model.save_pretrained('), ('    tokenizer.save_pretrained(', '      tokenizer.save_pretrained('), ('    print("Saved in"', '      print("Saved in"'), ("if finished:\n", "TRAINED = finished\nif finished:\n"), ("if Google stops him, run all again tomorrow", "if he is stopped, begin the next sitting"))
class_ = '''class TimeUp(Exception): pass
'''
EXAM = change(EXAM, ("def sit(name, tasks, answer):", class_ + "def sit(name, tasks, answer):"), ('        if t["id"] not in done:\n', '        if t["id"] not in done:\n            if time.time() > END: raise TimeUp\n'),
    ("FastLanguageModel.for_inference(model)\n", '''if not (PLACE.parent / "third_run/vitruvius_lora/adapter_model.safetensors").exists():          # the rival comes from Hugging Face
    from huggingface_hub import snapshot_download
    try: snapshot_download("LiberatorGalliae/Vitruvius-Tertius", local_dir=PLACE.parent / "third_run/vitruvius_lora", allow_patterns=["*.safetensors", "*.json"])
    except Exception as problem: print("Tertius did not come from Hugging Face:", problem)
FastLanguageModel.for_inference(model)
'''), ('for name, strength in (("half", 0.5), ("full", 1)):\n', 'try:\n  for name, strength in (("half", 0.5), ("full", 1)):\n'), ("put_in(HIM, 0); sit(", "  put_in(HIM, 0); sit("), ("if (TERTIUS /", "  if (TERTIUS /"), ('else: print("Tertius is not in this Drive, so he did not sit the exams.")', '  else: print("Tertius is not here, so he did not sit the exams.")'), ('print("All exams are done.")', '  print("All exams are done."); EXAMINED = True\nexcept TimeUp: print("\\nThe time is up. His answers are kept, and the exams go on in the next sitting.")'))
i = MARKS.index("\nprint(\"\\nThe whole report"); MARKS = MARKS[:i]

CELLS = [
("text", """# Septimus on Kaggle

The same lessons, training and exams as on the Colab page. Here he works with the page closed, so your phone may sleep.

**Before the first sitting**, open the settings of this notebook (on a phone: the menu with three lines or dots, then *Settings*, or the panel at the right):
- **Accelerator: GPU T4 x2**
- **Internet: On**

If Kaggle hides these two, it wants your phone number verified first, in the settings of your account.

**Then:** press **Save Version**, choose **Save & Run All (Commit)**, and press **Save**. You may close the page. **Look again after half an hour:** if that version has not failed by then, he is at work. If it has failed, send Opus the last lines of its log. He works up to eight and a half hours and then stops by himself, with his place kept.

**The next sitting:**
1. Open this notebook again and choose **Edit**.
2. Choose **Add Input** and look among your own work for the **output of this notebook**. Add it. If it is there from the last time, see that it is the newest version.
3. In box 2, change `SITTING = 1` to `2`, and the next time to `3`.
4. **Save Version, Save & Run All**, as before.

If the earlier sitting is not found, box 2 stops at once, so that no hours are wasted.

**You see how far he is** in the file `HOW_FAR.md` among the outputs of the finished version. When it says that all is done, the same outputs hold `report.md` and `septimus.zip`."""),
("code", INSTALL), ("code", SETTINGS), ("code", LOAD), ("code", MEASURE), ("code", TRAIN),
("code", only_if("TRAINED", "His training is not finished, so there are no exams yet.", EXAM)),
("code", only_if("EXAMINED", "The exams are not finished, so there are no marks yet.", MARKS)),
("code", """#@title 8. How far is he?
done, step, answers = how_far(PLACE)
if EXAMINED:
    with_him = Path("/tmp/for_drive/seventh_run"); shutil.rmtree(with_him.parent, ignore_errors=True); shutil.copytree(PLACE, with_him, ignore=shutil.ignore_patterns("saved_points", "lessons_*.json"))
    shutil.make_archive("/kaggle/working/septimus", "zip", with_him.parent, "seventh_run"); shutil.copy(PLACE / "report.md", "/kaggle/working/report.md")
    said = "All is done. Send report.md to Opus, and keep septimus.zip: it holds Septimus himself."
elif done: said = f"His training is finished, and {answers} exam answers are written. One more sitting for the rest of the exams."
else: said = f"He stands at step {step} of his training. His place is kept. One more sitting: Add Input, the output of this version, and SITTING = {SITTING + 1}."
Path("/kaggle/working/HOW_FAR.md").write_text(said + "\\n", encoding="utf-8"); print(said)"""),
]


def notebook():
    made = make_notebook.notebook(CELLS); made["metadata"]["kaggle"] = {"accelerator": "nvidiaTeslaT4", "isGpuEnabled": True, "isInternetEnabled": True, "language": "python", "sourceType": "notebook"}; return made


if __name__ == "__main__":
    path = Path(__file__).with_name("seventh_run_kaggle.ipynb"); path.write_text(json.dumps(notebook(), indent=1, ensure_ascii=False) + "\n", encoding="utf-8"); print("Wrote", path.name, "with", len(CELLS), "cells")

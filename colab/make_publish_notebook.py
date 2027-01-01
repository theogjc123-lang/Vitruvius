"""Write colab/publish.ipynb: put the trained Vitruvius on Hugging Face.    python3 colab/make_publish_notebook.py"""
import json
from pathlib import Path
import make_notebook

CELLS = [
("text", """# Put Vitruvius on Hugging Face

This page copies the trained Vitruvius from your Google Drive to your Hugging Face account. It trains nothing and needs no GPU.

**He will be public:** anyone can see and download him. Only what he learned, his marks and his exam answers are copied. Your conversations are not.

**Before you begin**
1. Sign in at [huggingface.co](https://huggingface.co), or make a free account.
2. Open [the page for keys](https://huggingface.co/settings/tokens), choose **Create new token**, then the kind named **Write**. Give it any name, and copy it.

**Then:** run box 1 and allow Google Drive. Run box 2 and paste the key where it asks. The key stays hidden and is not saved. Never paste it anywhere else, not even in a chat with Opus.

When box 2 is finished, delete the key on the same page. He stays where he is."""),
("code", """#@title 1. Find him in your Drive
import json, re
from pathlib import Path
from google.colab import drive
drive.mount("/content/drive")
DRIVE = Path("/content/drive/MyDrive/Vitruvius")
RUN = next((r for r in ("seventh_run", "sixth_run", "fifth_run", "third_run", "fourth_run", "second_run") if (DRIVE / r / "vitruvius_lora/adapter_model.safetensors").exists()), None)
if not RUN: raise SystemExit(f"I find no trained Vitruvius in {DRIVE}. Is this the Google account you trained him with?")
HIM = DRIVE / RUN / "vitruvius_lora"
print("Found him:", RUN + ",", round((HIM / "adapter_model.safetensors").stat().st_size / 1e6), "MB")"""),
("code", """#@title 2. Send him to Hugging Face
NAME = "" #@param {type:"string"}
NAME = NAME.strip() or {"sixth_run": "Vitruvius-Sextus", "fifth_run": "Vitruvius-Quintus", "fourth_run": "Vitruvius-Quartus", "third_run": "Vitruvius-Tertius"}.get(RUN, "Vitruvius-Secundus")      # each one has his own page
from getpass import getpass
from huggingface_hub import HfApi
api = HfApi(token=getpass("Paste your key here, then press Enter: ").strip())
try: who = api.whoami()["name"]
except Exception: raise SystemExit("Hugging Face does not accept this key. Copy it again, whole, and run this box once more.")
place = f"{who}/{NAME}"
if api.repo_exists(place) and not api.file_exists(place, "which_run.json"):
    raise SystemExit(f"{place} already exists and was not made by this page, so I leave it alone. Choose another NAME.")

report = DRIVE / RUN / "report.md"
marks = re.search(r"^## Marks\\n(.*?)(?=^## )", report.read_text(encoding="utf-8"), re.S | re.M) if report.exists() else None
card = f\"\"\"---
base_model: unsloth/Qwen2.5-Coder-7B-Instruct
library_name: peft
pipeline_tag: text-generation
language: en
tags: [age-of-empires-2, modding, lora]
---
# Vitruvius

A modding assistant for Age of Empires II: Definitive Edition, with the manners of a Roman architect. He writes map scripts, XS and AI scripts.

This is a LoRA: only what he learned ({RUN.replace('_', ' ')}). It works on top of Qwen2.5-Coder-7B-Instruct. He is meant to be used with his library, which looks up facts before he answers and checks his scripts afterwards.
The library, the lessons, their sources and the credits are at https://github.com/theogjc123-lang/Vitruvius

His scripts are checked by a program, not by the game. Try them before you trust them.

## Marks
{marks.group(1).strip() if marks else 'See the repository.'}
\"\"\"
api.create_repo(place, exist_ok=True, private=False)
api.upload_file(path_or_fileobj=json.dumps({"run": RUN}).encode(), path_in_repo="which_run.json", repo_id=place)
print("Sending. This can take a few minutes ...")
api.upload_folder(folder_path=str(HIM), repo_id=place, allow_patterns=["adapter_model.safetensors", "adapter_config.json", "*token*.json", "vocab.json", "merges.txt", "*.jinja"])
if report.exists(): api.upload_file(path_or_fileobj=str(report), path_in_repo="report.md", repo_id=place)
api.upload_file(path_or_fileobj=card.encode(), path_in_repo="README.md", repo_id=place)
there = api.get_paths_info(place, ["adapter_model.safetensors"])
if not there or there[0].size != (HIM / "adapter_model.safetensors").stat().st_size: raise SystemExit("He did not arrive whole. Run this box again.")
del api
print("\\nDone, he arrived whole. Send this line to Opus:\\nhttps://huggingface.co/" + place)
print("\\nNow you can delete the key: https://huggingface.co/settings/tokens")"""),
]


def notebook():
    made = make_notebook.notebook(CELLS)
    made["metadata"].pop("accelerator"); made["metadata"]["colab"].pop("gpuType")
    return made


if __name__ == "__main__":
    Path(__file__).with_name("publish.ipynb").write_text(json.dumps(notebook(), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

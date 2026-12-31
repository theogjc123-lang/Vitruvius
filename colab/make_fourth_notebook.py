"""Write colab/fourth_run.ipynb.    python3 colab/make_fourth_notebook.py
The third run again, with the lessons on good sense, and each lesson read once instead of twice."""
import json
from pathlib import Path
import make_notebook, make_third_notebook as third

change = third.change
_, INSTALL, SETTINGS, LOAD, MEASURE, TRAIN, EXAM, TALK = [text for _, text in third.CELLS]

CELLS = [
("text", """# Vitruvius, the fourth run: good sense

**What to do:** in the menu, choose **Runtime, then Run all**. Choose *Run anyway* when Google warns you, then allow Google Drive, with the same Google account as before.

Keep this page open and the screen awake. If Google stops it, open it again and choose *Run all*: it goes on from the last saved point. When the marks appear, choose **Runtime, then Disconnect and delete runtime**.

What is new:
- Lessons on good sense: scripts whose names are all right and which still do something foolish, what a script truly does, and advice that fits the question.
- He reads every lesson once, not twice. The third Vitruvius did better when his schooling was turned down to half strength.

The earlier ones are not touched. This one is saved beside them, in `Vitruvius/fourth_run`."""),
("code", INSTALL),
("code", change(SETTINGS, ("TIMES = 2", "TIMES = 1"), ("Vitruvius/third_run", "Vitruvius/fourth_run"), ("/content/third_run", "/content/fourth_run"), ('"mending_v1": 90,', '"mending_v1": 90, "mending_v2": 52,'))),
("code", LOAD), ("code", MEASURE), ("code", TRAIN),
("code", change(EXAM, ("The third run of Vitruvius", "The fourth run of Vitruvius"),
    ('[("Untrained, from memory", SECOND / "before.jsonl"), ("Second run, from memory", SECOND / "after.jsonl"),\n     ', '['),
    ('("Third run, with his library", file)', '("Third run, with his library", PLACE.parent / "third_run/after.jsonl"), ("Fourth run, with his library", file)'))),
("code", TALK)]


if __name__ == "__main__":
    path = Path(__file__).with_name("fourth_run.ipynb")
    path.write_text(json.dumps(make_notebook.notebook(CELLS), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Wrote", path.name, "with", len(CELLS), "cells")

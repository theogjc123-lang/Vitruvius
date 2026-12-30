# Training data

- `vitruvius_v1.jsonl`: 1,183 exercises built from the verified tables by `scripts/build_training_data.py`. `vitruvius_v1_sources.csv` gives the source of each line.
- `projects_v1.jsonl`: whole projects from one request. The files in each answer are the ones in `projects/`, which are built and tested.
- `techniques_v1.jsonl`: map-making techniques, each with the reason it works. The first is round maps.
- `old_sorted/`: the earlier `VitruviusAI.jsonl`, sorted by `scripts/sort_old_training.py`.
  - `keep.jsonl`: at least one check applied and found no fault. This does not prove every statement is true.
  - `repair.jsonl`: a specific fault was found.
  - `unchecked.jsonl`: nothing here can check it yet. Do not train on it.
  - `report.csv`: every old line, its result and the reason.
  - Not stored here: 96 discarded lines, and 95 whose answer is a whole file written by somebody else. The report lists both.

No script in these files has been run in the game by this project.

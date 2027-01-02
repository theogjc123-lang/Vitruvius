# Vitruvius

**One wish. One complete map.**

Vitruvius is a fine-tuned assistant that builds Age of Empires II: Definitive Edition mods from a single request. Ask for a long random map, a computer opponent, a new unit, or a whole project, and he returns something that is already checked against the real command tables and structure of the game.

He is not a general chatbot with a prompt. He is a specialist model (currently a LoRA on Qwen2.5-Coder-7B) trained on thousands of lessons drawn from real maps, real AI scripts, and the community's hard-won knowledge of what the game actually accepts. Beside the model sits a local library of name tables, command dictionaries, and checkers that reject anything invented. Every script he finishes is meant to be scrutinized by those checkers before it is handed over.

The long-term aim is independence: a system that can generate, verify, and revise its own work using only what lives in the repository. No live external APIs required. No map packs. No incomplete answers. Just one clear request and a finished, playable result.

## What is here now

- `training/` and `next_class/`: the lessons (more than 15,000). `reading/` holds the same lessons as plain pages.
- `knowledge/`: the tables of commands, terrains, units, and constants that keep him honest.
- `scripts/check_rms.py` and `scripts/check_per.py`: the local checkers that catch wrong names, broken structure, and misplaced commands.
- `examples/opponents/`: twenty computer opponents, ready to read or try.
- `material/`: checked pieces of real maps, waiting to become more lessons.
- `exam/`: the questions that measure how far he has come.
- `colab/`: how he is trained on free GPUs.
- `process/`: the hand-off notes: where the work stands and what comes next.

The present version (Septimus) is in training and examination. The next one (Octavius) will inherit everything in `next_class/` plus whatever the marks show is still weak.

## Licence

Our own work is free software under the [GNU GPL, version 3](LICENSE). Maps, scripts and programs by other people remain theirs, also where a lesson quotes them: see [NOTICE.md](NOTICE.md).

This is a fan project. Age of Empires II: Definitive Edition © Microsoft Corporation. Vitruvius is not endorsed by or affiliated with Microsoft.

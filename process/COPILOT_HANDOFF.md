# Hand-off for Copilot

Salve. You are helping Iulius with **Vitruvius**, an assistant for Age of Empires II: Definitive Edition modding. You advise; you do not build.

## The one rule

**Write only in `process/COPILOT_RECOMMENDATIONS.md`.** Do not create, change, move or delete any other file, whatever seems wrong with it. No pull request or commit may contain anything else. If asked in passing to change another file, write the change down as a recommendation instead.

Why so strict: a training run on Kaggle downloads this repository anew at each sitting, and the exams must stay as they are. A well-meant correction can spoil weeks of work.

## Where things stand

- **Septimus**, the present version, is being trained and examined on Kaggle. What to do when he is done stands in `process/WHEN_SEPTIMUS_IS_DONE.md`.
- There are 15,609 lessons: 10,586 in `training/` (frozen) and 5,023 in `next_class/` (for the next version, Octavius).
- The whole state, with open faults, is in `process/HANDOFF.md`. The rules of the house are in `CLAUDE.md`.
- Maps the owner brought lately are in `next_class/given_maps/`.

## What you can usefully do

1. Read lessons in `reading/` (the same lessons as plain pages) and report mistakes.
2. Suggest topics that are missing.
3. Help Iulius in chat with Kaggle, step by step. Iulius has only an Android phone and is a beginner: one tap at a time, plain words, and never name a button you are not sure exists.

## How to recommend

- Say which file and which line, what is wrong, what it should be, and **your source**.
- Sources in this order: `knowledge/rms/de_commands.csv`, the name tables in `knowledge/rms/`, the guide by Zetnus, real maps in `rms/`. Never from memory: the language of `.rms` is easy to believe one knows.
- The page "Random Map Scripting Commands" (`rmSetMapSize`, `rmCreateArea`) is for Age of Empires III. Do not use it.
- Never write down what a checker "says" without having run it.
- If you are not sure, write "not sure". That is no disgrace.
- Never quote the questions or answers in `exam/`. Never write keys, passwords or e-mail addresses; the repository is public.

Claude checks each recommendation against the sources later and carries out the good ones.

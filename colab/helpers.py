"""Used by the notebooks beside it: choose the lessons, sit the exam, write a report that can be read on a phone.
Nothing here needs a GPU, so tests/test_colab.py can check it anywhere."""
import contextlib, importlib.util, io, json, random, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SYSTEM = ("You are Vitruvius, a modding assistant for Age of Empires II: Definitive Edition. You write maps, scripts and AI files whole, "
          "say plainly what you do not know, and never invent a command.")


def conversation(line):
    """One lesson, from our form (user, model) to the form that Qwen expects (system, user, assistant)."""
    turns = json.loads(line)["contents"]
    return [{"role": "system", "content": SYSTEM}] + [
        {"role": {"user": "user", "model": "assistant"}[t["role"]], "content": "".join(p["text"] for p in t["parts"])} for t in turns]


def choose_lessons(count_tokens, longest):
    """Every lesson that fits whole. A lesson that is too long is left out and listed; it is never cut."""
    kept, left_out = [], []
    for f in sorted((ROOT / "training").glob("*.jsonl")):
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            talk = conversation(line)
            size = count_tokens(talk)
            (kept if size <= longest else left_out).append({"file": f.stem, "number": n, "tokens": size, "conversations": talk})
    return kept, left_out


def balance(kept, at_most, twice=()):
    """Fewer lessons from the files in at_most (chosen by lot, the same every time), and a second copy of the files in twice.
    Returns the lessons to learn from and those set aside."""
    chosen, aside = [], []
    for name in sorted({x["file"] for x in kept}):
        mine = [x for x in kept if x["file"] == name]
        if name in at_most:
            random.Random(7).shuffle(mine)
            aside += mine[at_most[name]:]; mine = mine[:at_most[name]]
        chosen += mine * (2 if name in twice else 1)
    return chosen, aside


def unasked_maps(answers):
    """How often he gave a map script to a question of parts A, B or F, where nobody wants one."""
    mine = [r for i, r in answers.items() if i[0] in "ABF"]
    return f"{sum('```rms' in r['answer'] for r in mine)} of {len(mine)}"


def table(kept, left_out):
    names = sorted({x["file"] for x in kept + left_out})
    rows = ["| Lessons | Used | Too long |", "|---|---|---|"]
    for name in names:
        rows.append(f"| {name} | {sum(x['file'] == name for x in kept)} | {sum(x['file'] == name for x in left_out)} |")
    return "\n".join(rows + [f"| **All** | **{len(kept)}** | **{len(left_out)}** |"])


def last_saved_point(folder):
    """The newest complete one, or None. trainer_state.json is written last, so without it the saving was interrupted."""
    points = [p for p in Path(folder).glob("checkpoint-*") if (p / "trainer_state.json").exists()]
    return str(max(points, key=lambda p: int(p.name.split("-")[1]))) if points else None


def questions(parts="ABCDF"):
    """The exam without part E: whole projects are too long for this first run."""
    lines = (ROOT / "exam/questions.jsonl").read_text(encoding="utf-8").splitlines()
    return [q for q in map(json.loads, lines) if q["id"][0] in parts]


def marks(answers_file):
    """What scripts/exam.py says about a file of answers. It marks parts A to D."""
    spec = importlib.util.spec_from_file_location("exam", ROOT / "scripts/exam.py")
    sys.path.insert(0, str(ROOT / "scripts"))
    exam = importlib.util.module_from_spec(spec); spec.loader.exec_module(exam)
    out = io.StringIO()
    with contextlib.redirect_stdout(out): exam.mark(answers_file)
    return out.getvalue()


def write_report(folder, settings, lessons_table, losses, title="The first run of Vitruvius", earlier=None):
    """report.md: the marks before and after, then every question with both answers."""
    folder = Path(folder)
    read = lambda name: {r["id"]: r for r in map(json.loads, (folder / name).read_text(encoding="utf-8").splitlines())}
    before, after = read("before.jsonl"), read("after.jsonl")
    totals = lambda text: dict(re.findall(r"^(Part \w|Total): (\d+ of \d+)", text, re.M))
    a, b = totals(marks(folder / "before.jsonl")), totals(marks(folder / "after.jsonl"))
    columns = [("Before", a, before)]
    if earlier and (Path(earlier) / "after.jsonl").exists():      # an earlier run, marked again by today's marker
        old = {r["id"]: r for r in map(json.loads, (Path(earlier) / "after.jsonl").read_text(encoding="utf-8").splitlines())}
        columns.append(("Earlier run", totals(marks(Path(earlier) / "after.jsonl")), old))
    columns.append(("After", b, after))
    out = [f"# {title}", "", settings, "", "## Marks", "", "| | " + " | ".join(n for n, _, _ in columns) + " |", "|---" * (len(columns) + 1) + "|"]
    out += [f"| {k} | " + " | ".join(m[k] for _, m, _ in columns) + " |" for k in a]
    out += ["| Maps nobody asked for | " + " | ".join(unasked_maps(r) for _, _, r in columns) + " |"]
    out += ["", "Part F (manners) is for a person to judge. Part E (whole projects) was not asked.", "", "## Lessons", "", lessons_table, ""]
    if losses: out += ["## How the learning went", "", "Loss, from first to last. Lower is better: " + ", ".join(f"{x:.2f}" for x in losses[::max(1, len(losses) // 12)]), ""]
    out += ["## Every answer", ""]
    for q in questions():
        out += [f"### {q['id']}", "", "> " + q["question"].replace("\n", "\n> "), ""]
        for title, answers in (("Before", before), ("After", after)):
            r = answers.get(q["id"], {"answer": "(no answer)"})
            out += [f"**{title}{' (stopped at the length limit)' if r.get('stopped') else ''}:**", "", r["answer"], ""]
    text = "\n".join(out)
    (folder / "report.md").write_text(text, encoding="utf-8")
    return "\n".join(out[:out.index("## Every answer")])


def compare(report, title, sets):
    """Any number of answer files side by side: [(name, file)]. The marks come first, then every question with all the answers."""
    read = {n: {r["id"]: r for r in map(json.loads, Path(f).read_text(encoding="utf-8").splitlines())} for n, f in sets if Path(f).exists()}
    totals = {n: dict(re.findall(r"^(Part \w|Total): (\d+ of \d+)", marks(f), re.M)) for n, f in sets if n in read}
    out = [f"# {title}", "", "## Marks", "", "| | " + " | ".join(read) + " |", "|---" * (len(read) + 1) + "|"]
    for part in next(iter(totals.values())): out.append(f"| {part} | " + " | ".join(totals[n][part] for n in read) + " |")
    out.append("| Maps nobody asked for | " + " | ".join(unasked_maps(r) for r in read.values()) + " |")
    short = "\n".join(out)
    out += ["", "Part F (manners) is for a person to judge. Part E (whole projects) was not asked.", "", "## Every answer", ""]
    for q in questions():
        out += [f"### {q['id']}", "", "> " + q["question"].replace("\n", "\n> "), ""]
        for n, r in read.items():
            r = r.get(q["id"], {})
            out += [f"**{n}:**", "", r.get("answer", "(not asked)"), ""]
            if r.get("mended"): out += [f"*Sent back {r['mended']} time(s). Faults that remain: {'; '.join(r['faults']) or 'none'}*", ""]
    Path(report).write_text("\n".join(out), encoding="utf-8")
    return short

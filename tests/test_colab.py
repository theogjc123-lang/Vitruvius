"""The Colab notebook and its helpers, as far as they can be checked without a GPU."""
import importlib.util, json, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"colab/{name}.py")
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


helpers, maker = load("helpers"), load("make_notebook")


class Colab(unittest.TestCase):
    def test_notebook_is_up_to_date(self):
        self.assertEqual(json.loads((ROOT / "colab/second_run.ipynb").read_text(encoding="utf-8")), maker.notebook())

    def test_code_is_python(self):
        for kind, text in maker.CELLS:
            if kind == "code" and "%%capture" not in text:
                compile("\n".join(l.replace("!git", "pass #") for l in text.splitlines()), "cell", "exec")

    def test_no_lesson_is_cut_or_lost(self):
        size = lambda talk: sum(len(t["content"]) for t in talk)
        kept, left_out = helpers.choose_lessons(size, 12000)
        lines = [l for f in sorted((ROOT / "training").glob("*.jsonl")) for l in f.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(len(kept) + len(left_out), len(lines))
        everything = {(x["file"], x["number"]): x for x in kept + left_out}
        self.assertEqual(len(everything), len(lines))
        for f in sorted((ROOT / "training").glob("*.jsonl")):
            for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                told = [p["text"] for t in json.loads(line)["contents"] for p in t["parts"]]
                talk = everything[f.stem, n]["conversations"]
                self.assertEqual("".join(told), "".join(t["content"] for t in talk[1:]))
                self.assertEqual([t["role"] for t in talk[1:]], ["user", "assistant"] * (len(talk) // 2))
        self.assertTrue(all(x["tokens"] <= 12000 for x in kept) and all(x["tokens"] > 12000 for x in left_out))

    def test_half_saved_point_is_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIsNone(helpers.last_saved_point(d))
            for n in (75, 100, 125): (Path(d) / f"checkpoint-{n}").mkdir()
            for n in (75, 100): (Path(d) / f"checkpoint-{n}/trainer_state.json").write_text("{}")
            self.assertTrue(helpers.last_saved_point(d).endswith("checkpoint-100"))

    def test_balance_keeps_whole_lessons_and_repeats_itself(self):
        kept, _ = helpers.choose_lessons(lambda talk: sum(len(t["content"]) for t in talk), 13000)
        chosen, aside = helpers.balance(kept, {"maps_v1": 25}, ["talk_v1"])
        count = lambda rows, name: sum(x["file"] == name for x in rows)
        self.assertEqual(count(chosen, "maps_v1"), 25)
        self.assertEqual(count(chosen, "maps_v1") + count(aside, "maps_v1"), count(kept, "maps_v1"))
        self.assertEqual(count(chosen, "talk_v1"), 2 * count(kept, "talk_v1"))
        self.assertEqual(count(chosen, "costs_v1"), count(kept, "costs_v1"))
        self.assertEqual(chosen, helpers.balance(kept, {"maps_v1": 25}, ["talk_v1"])[0])

    def test_report(self):
        with tempfile.TemporaryDirectory() as d:
            for name in ("before", "after"):
                rows = [{"id": q["id"], "answer": f"{name} {q['id']}", "stopped": False} for q in helpers.questions()]
                (Path(d) / f"{name}.jsonl").write_text("\n".join(map(json.dumps, rows)))
            short = helpers.write_report(d, "settings", "table", [2.0, 1.0])
            whole = (Path(d) / "report.md").read_text(encoding="utf-8")
            self.assertIn("| Total |", short)
            self.assertIn("| Earlier run |", helpers.write_report(d, "settings", "table", [2.0], "Second", d))
            for q in helpers.questions(): self.assertIn(f"after {q['id']}\n", whole)


if __name__ == "__main__":
    unittest.main()

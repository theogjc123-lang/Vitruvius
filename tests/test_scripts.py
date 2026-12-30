"""The AI and XS files in training/scripts_v1.jsonl must be whole, credited and sound."""
import csv, hashlib, json, re, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = ROOT / "training"
FENCE = re.compile(r"^(`{3,})(per|xs)\n(.*?)\n\1$", re.S | re.M)


class Scripts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lessons = [json.loads(l)["contents"] for l in (T / "scripts_v1.jsonl").read_text(encoding="utf-8").splitlines()]
        cls.blocks = {i: [(m[2], m[3]) for m in FENCE.finditer(c[1]["parts"][0]["text"])] for i, c in enumerate(cls.lessons, 1)}
        with open(T / "scripts_v1_sources.csv", encoding="utf-8") as f:
            cls.sources = list(csv.DictReader(f))

    def test_every_file_is_exactly_its_source(self):
        for s in self.sources:
            sums = [hashlib.sha256(t.encode()).hexdigest() for _, t in self.blocks[int(s["line"])]]
            self.assertIn(s["sha256_of_script"], sums, s["script"])
            self.assertIn(s["author_named_in_file"], self.lessons[int(s["line"]) - 1][1]["parts"][0]["text"].split("```")[0])
        self.assertEqual(len({s["sha256_of_script"] for s in self.sources}), len(self.sources))
        self.assertEqual({int(s["line"]) for s in self.sources}, set(self.blocks))

    def test_ai_brackets_balance(self):
        for i, blocks in self.blocks.items():
            for kind, text in blocks:
                if kind == "per":
                    bare = re.sub(r'"[^"\n]*"', '""', re.sub(r";[^\n]*", "", text))
                    self.assertEqual(bare.count("("), bare.count(")"), i)

    def test_no_private_address(self):
        for c in self.lessons:
            self.assertNotRegex(c[1]["parts"][0]["text"], r"[\w.]+@[\w-]+\.\w+")

    def test_xs_with_the_real_checker(self):
        try: import AoE2ScenarioParser
        except ImportError: self.skipTest("needs AoE2ScenarioParser")
        tool = Path(AoE2ScenarioParser.__file__).parent / "dependencies/xs-check/xs-check"
        stub = "void research(int p = 0) {}\nvoid nerf(int q = 0) {}\n"  # stands for AlltechFunction.xs, not in the lesson
        seen = 0
        with tempfile.TemporaryDirectory() as d:
            for i, blocks in self.blocks.items():
                if blocks[0][0] != "xs": continue
                text = re.sub(r"^include .*$", "", "\n".join(t for _, t in blocks), flags=re.M)
                if "Bannerlord" in self.lessons[i - 1][1]["parts"][0]["text"][:200]: text = stub + text
                f = Path(d) / f"{i}.xs"; f.write_text(text, encoding="utf-8")
                out = subprocess.run([str(tool), str(f)], capture_output=True, text=True)
                said = out.stdout + out.stderr
                self.assertIn("inished analysing" if "No errors" not in said else "No errors", said)
                self.assertNotRegex(said, r"Error: \w+", str(i))
                seen += 1
        self.assertEqual(seen, 6)


if __name__ == "__main__":
    unittest.main()

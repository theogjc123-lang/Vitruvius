"""The maps in the training files must be whole, unaltered and credited."""
import csv, hashlib, json, re, unittest
from pathlib import Path

T = Path(__file__).resolve().parent.parent / "training"
FILES = ("maps_v1", "maps_long_v1")


class Maps(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lessons = {}
        for f in FILES:
            for i, line in enumerate((T / f"{f}.jsonl").read_text(encoding="utf-8").splitlines(), 1):
                c = json.loads(line)["contents"]
                assert [x["role"] for x in c] == ["user", "model"]
                cls.lessons[f, i] = (c[0]["parts"][0]["text"], c[1]["parts"][0]["text"])
        table = (T / "maps_v1_sources.csv").read_text(encoding="utf-8").splitlines()
        cls.sources = {(r["file"], int(r["line"])): r for r in csv.DictReader(table)}

    def test_every_map_is_exactly_its_source(self):
        self.assertEqual(set(self.lessons), set(self.sources))
        for key, (_, answer) in self.lessons.items():
            code = answer.split("```rms\n", 1)[1].rsplit("\n```\n", 1)[0]
            self.assertEqual(hashlib.sha256(code.encode()).hexdigest(), self.sources[key]["sha256_of_map"], self.sources[key]["map"])

    def test_no_request_or_map_repeats(self):
        for column in ([q for q, _ in self.lessons.values()], [r["sha256_of_map"] for r in self.sources.values()]):
            self.assertEqual(len(column), len(set(column)))

    def test_known_authors_are_credited(self):
        for key, (_, answer) in self.lessons.items():
            self.assertIn(self.sources[key]["author_named_in_file"], answer.split("```rms", 1)[0])

    def test_no_map_is_cut_off(self):
        for key, (_, answer) in self.lessons.items():
            code = answer.split("```rms\n", 1)[1].rsplit("\n```\n", 1)[0]
            bare = re.sub(r"/\*.*?\*/", " ", code, flags=re.S)
            self.assertNotIn("/*", bare.split(), self.sources[key]["map"])


if __name__ == "__main__":
    unittest.main()

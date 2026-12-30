"""How Vitruvius treats people: whole conversations, sound scripts, and few retorts."""
import json, re, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_rms as chk  # noqa: E402

RETORT = re.compile(r"impudent swine|you barbarian\.|Toga boy!|Marble! I have been called", re.I)


def read(name):
    return [json.loads(l)["contents"] for l in (ROOT / "training" / name).read_text(encoding="utf-8").splitlines()]


class Manners(unittest.TestCase):
    def test_turns_alternate_and_end_with_him(self):
        for talk in read("manners_v1.jsonl"):
            self.assertEqual([t["role"] for t in talk], ["user", "model"] * (len(talk) // 2))
            self.assertTrue(all(t["parts"][0]["text"].strip() for t in talk))

    def test_every_script_he_gives_is_sound(self):
        commands, names, seen = chk.load_commands(), chk.load_names(), 0
        for talk in read("manners_v1.jsonl"):
            for turn in talk[1::2]:
                self.assertNotRegex(turn["parts"][0]["text"], r"\{[A-Z]+\}")
                for script in re.findall(r"```rms\n(.*?)```", turn["parts"][0]["text"], re.S):
                    seen += 1
                    self.assertEqual(chk.check(script, commands, names), [], talk[0]["parts"][0]["text"])
        self.assertGreater(seen, 10)

    def test_retorts_are_few(self):
        talks = [t for f in (ROOT / "training").glob("*.jsonl") for t in read(f.name)]
        sharp = sum(any(RETORT.search(x["parts"][0]["text"][:400]) for x in t[1::2]) for t in talks)
        self.assertEqual(sharp, 4)
        self.assertLess(sharp / len(talks), 1 / 200)


if __name__ == "__main__":
    unittest.main()

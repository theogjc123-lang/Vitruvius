"""Run: python3 tests/test_hooks.py     Every script in the lessons on hooks is sound, and the whole project stands there as it is built."""
import json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'colab')]
import check_per, check_rms, hook_lessons as H, xs_guide_lessons as xs
L = [[x['parts'][0]['text'] for x in json.loads(l)['contents']] for l in (ROOT / 'next_class/hooks_v1.jsonl').read_text(encoding='utf-8').splitlines()]


class Hooks(unittest.TestCase):
    def test_current(self): self.assertEqual(L, [[q, a] for q, a, _ in H.rows()])
    def test_whole_project(self):
        got = dict(re.findall(r'## `([^`]+)`\n````\w+\n(.*?)\n````', L[0][1], re.S)); self.assertEqual(list(got), H.SOURCES)
        for n, t in got.items(): self.assertEqual(t, (H.HOME / n).read_text(encoding='utf-8').rstrip(), n)
        self.assertLess(len(L[0][1]), 36000)
    def test_short_scripts(self):
        for q, a in L[1:]:
            self.assertLess(len(a), 1100, q)
            for kind, t in re.findall(r'```(\w+)\n(.*?)\n```', a, re.S):
                if kind == 'rms': self.assertEqual(check_rms.check(t), [], q)
                if kind == 'per': self.assertEqual(check_per.faults(t), [], q)
                if kind == 'xs' and 'include' not in t and xs.checker(): self.assertEqual(xs.check(t), [], q)


if __name__ == '__main__': unittest.main()

"""Run: python3 tests/test_fair.py     Every script in the lessons on fairness is sound, and no command of another game is taught."""
import json, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'colab')]
import check_rms, fair_lessons as F
L = [[x['parts'][0]['text'] for x in json.loads(l)['contents']] for l in (ROOT / 'next_class/fair_v1.jsonl').read_text(encoding='utf-8').splitlines()]


class Fair(unittest.TestCase):
    def test_current(self): self.assertEqual(L, [list(x) for x in F.L])
    def test_scripts(self):
        seen = 0
        for q, a in L:
            self.assertLess(len(a), 1100, q)
            for t in re.findall(r'```rms\n(.*?)\n```', a, re.S):
                seen += 1; self.assertEqual(check_rms.check(t if t.startswith('<') else '<OBJECTS_GENERATION>\n' + t), [], q); self.assertNotRegex(t, r'\brm[A-Z]')
                if re.search(r'GOLD|STONE|FORAGE|BOAR', t): self.assertIn('set_gaia_object_only', t)
        self.assertGreater(seen, 7)


if __name__ == '__main__': unittest.main()

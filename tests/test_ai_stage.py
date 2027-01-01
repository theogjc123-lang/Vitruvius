"""The practice stage for whole AIs: real costs, and a proven AI that lives on it for an hour.    python3 tests/test_ai_stage.py"""
import sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / 'scripts')]
import ai_stage as S


class Stage(unittest.TestCase):
    def test_book(self):
        b = S.book(); self.assertEqual(b['villager'][3:], ({'food': 50}, 25)); self.assertEqual(b['feudal-age'][3], {'food': 500}); self.assertEqual(b['knight-line'][1:4], ('stable', 2, {'food': 60, 'gold': 75}))
        self.assertFalse([t for t in [*S.AFTER, *S.AFTER.values(), *S.LINES, *S.BUILDINGS] if t not in b])

    def test_a_proven_ai_lives(self):
        d = ROOT / 'projects/cincinnatus/source/Cincinnatus'; code = '\n'.join((d / f'{n}.per').read_text(encoding='utf-8') for n in ('names', 'economy', 'town', 'army')).replace('(goal gl-state state-plough)', '(true)')
        s = S.rehearse(code); self.assertEqual([w for _, w, _ in s.diary], ['feudal-age', 'castle-age', 'imperial-age']); self.assertEqual(s.count('villager'), 70)
        s = S.rehearse(code.replace('(build mill)', '(do-nothing)').replace('(build barracks)', '(do-nothing)')); self.assertFalse(s.diary)          # one Dark Age building is not enough


if __name__ == '__main__': unittest.main()

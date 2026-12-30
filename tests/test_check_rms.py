"""Run: python3 -m unittest discover tests"""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'scripts'))
import check_rms


class Checker(unittest.TestCase):
    def kinds(self, t): return {f[0] for f in check_rms.check(t)}
    def test_good(self): self.assertEqual(check_rms.check('<LAND_GENERATION> create_land { terrain_type GRASS land_position 5 5 }'), [])
    def test_unclosed_block(self): self.assertIn('error', self.kinds('<LAND_GENERATION> create_land { base_size 3'))
    def test_unclosed_if(self): self.assertIn('error', self.kinds('if TINY_MAP'))
    def test_invented_command(self): self.assertIn('unknown', self.kinds('#import foo.rms'))
    def test_missing_argument(self): self.assertIn('argument', self.kinds('<LAND_GENERATION> create_land { land_position 5 }'))
    def test_wrong_section(self): self.assertIn('misplaced', self.kinds('<LAND_GENERATION> create_object GOLD { }'))
    def test_unknown_name(self): self.assertIn('name', self.kinds('<LAND_GENERATION> base_terrain LASAGNE'))


if __name__ == '__main__': unittest.main()

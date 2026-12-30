"""python -m unittest tests/test_round_map.py"""
import re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / 'scripts'))
import check_rms, make_round_map as m


class Ring(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / 'maps/orbis/Orbis.rms').read_text()
        self.points = [tuple(map(int, p)) for p in re.findall(r'RING_BASE number_of_tiles 1 clumping_factor 40 land_position (\d+) (\d+)', self.text)]

    def test_file_is_current(self): self.assertEqual(self.text, m.script())

    def test_no_leak_and_room_for_players(self):
        for name, size in m.SIZES.items():
            grid = m.flood(self.points, m.ring_base(size), size)
            inside = sum(row.count(0) for row in grid) / size ** 2
            corners = sum(row.count(2) for row in grid)
            print(name, size, f'inside {inside:.0%}')
            self.assertEqual(grid[size // 2][size // 2], 0); self.assertGreater(inside, .5); self.assertGreater(corners, 0)
            self.assertTrue(all(grid[a][b] for a, b in ((0, 0), (0, size - 1), (size - 1, 0), (size - 1, size - 1))))

    def test_a_missing_stretch_leaks(self):
        self.assertTrue(m.leaks(self.points[12:], 5, 240))

    def test_small_pieces_leak_on_ludicrous(self):
        self.assertTrue(m.leaks(self.points, 3, 480))


if __name__ == '__main__': unittest.main()

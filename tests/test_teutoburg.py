"""Run: python3 -m unittest tests/test_teutoburg.py     (needs pillow)
Checks both versions of the mod, that the two seasons differ only where they should, and that the clearings have room."""
import math, re, shutil, subprocess, sys, tempfile, unittest, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'projects/teutoburg'; OLD = P / 'first_version'; MAPS = 'resources/_common/random-map-scripts'
sys.path[:0] = [str(ROOT / 'scripts'), str(P)]; sys.modules.pop('build', None)
import build
from check_rms import check
read = lambda folder, name: (folder / 'out/Teutoburg' / MAPS / f'{name}.rms').read_text()
bare = lambda text: re.sub(r'/\*.*?\*/', '', text, flags=re.S).split()


class Teutoburg(unittest.TestCase):
    def test_all_three_maps_are_sound_and_current(self):
        self.assertEqual(check(read(OLD, 'Teutoburg')), []); self.assertEqual(read(OLD, 'Teutoburg'), (OLD / 'source/Teutoburg.rms').read_text())
        for season in build.SEASONS: self.assertEqual(check(read(P, season)), []); self.assertEqual(read(P, season), build.fill(season)); self.assertNotIn('@', re.sub(r'/\*.*?\*/', '', read(P, season), flags=re.S))
        names = zipfile.ZipFile(P / 'out/Teutoburg.zip').namelist(); self.assertTrue({f'{MAPS}/{s}.{e}' for s in build.SEASONS for e in ('rms', 'png')} | {'info.json'} <= set(names))

    def test_summer_is_the_map_they_know(self): self.assertEqual(bare(read(P, 'Teutoburg')), bare(read(OLD, 'Teutoburg')))

    def test_winter_differs_only_in_the_marks(self):
        a, b = bare(read(P, 'Teutoburg')), bare(read(P, 'Teutoburg Winter')); self.assertEqual(len(a), len(b)); s, w = (build.SEASONS[n] for n in ('Teutoburg', 'Teutoburg Winter'))
        self.assertLessEqual({(x, y) for x, y in zip(a, b) if x != y}, {(str(s[k]), str(w[k])) for k in s if k != 'colours'})
        self.assertFalse({'PINE_FOREST', 'GRASS', 'PINETREE'} & set(b))

    def test_every_home_has_one_road(self):
        for text in (read(OLD, 'Teutoburg'), read(P, 'Teutoburg Winter')):
            land = text[text.index('<LAND'):text.index('<TERRAIN')]; self.assertEqual(re.findall(r'^create_connect\w+', land, re.M), ['create_connect_to_nonplayer_land'])
            self.assertEqual(len(re.findall(r'^create_land', land, re.M)), 1); self.assertNotIn('zone 2', land)

    def test_there_is_room(self):
        for size, players in ((120, 2), (144, 3), (168, 4), (200, 6), (220, 8), (240, 8)):
            ring, home, grove = .38 * size, math.sqrt(480 / math.pi), math.sqrt(260 / math.pi)
            self.assertGreater(ring - home - grove, 15, size); self.assertGreater(2 * ring * math.sin(math.pi / players) - 2 * home, 25, size); self.assertGreater(size / 2 - ring - home, 1, size)

    def test_a_forgotten_mark_stops_the_build(self):
        with tempfile.TemporaryDirectory() as d:
            shutil.copytree(P / 'source', f'{d}/source'); t = (P / 'build.py').read_text(); self.assertIn('DEER=3, ', t); (Path(d) / 'build.py').write_text(t.replace('DEER=3, ', ''))
            r = subprocess.run([sys.executable, 'build.py'], cwd=d, capture_output=True, text=True); self.assertNotEqual(r.returncode, 0); self.assertIn("Teutoburg Winter: the map and SEASONS disagree about ['DEER']", r.stderr)


if __name__ == '__main__': unittest.main()

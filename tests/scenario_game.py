"""Shared by the scenario tests: plays the real triggers of a built scenario with its real XS, outside the game.
The XS is compiled by g++ against stand-ins. Nobody walks or fights; only the clockwork is tested."""
import ctypes, re, shutil, subprocess, tempfile
from pathlib import Path
from AoE2ScenarioParser import settings
from AoE2ScenarioParser.datasets.conditions import ConditionId as C
from AoE2ScenarioParser.datasets.effects import EffectId as E
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario
settings.PRINT_STATUS_UPDATES = False
READ, LIBS = {}, {}
STAND_INS = r"""
extern "C" { int V[256]; float R[400]; int seed = 1; int faults = 0; }
#include <map>
std::map<int, int> A; int arrays = 0, length = 0;
const int cAttributeFood = 0, cAttributeWood = 1, cAttributeGold = 3;
int xsTriggerVariable(int i) { return V[i]; }
void xsSetTriggerVariable(int i, int v) { V[i] = v; }
float xsPlayerAttribute(int p, int r) { return R[r]; }
void xsSetPlayerAttribute(int p, int r, float v) { R[r] = v; }
int xsArrayCreateInt(int n, int v, const char* s) { if (arrays++) faults++; length = n; for (int i = 0; i < n; i++) A[i] = v; return 0; }
int xsArrayGetInt(int a, int i) { if (i < 0 || i >= length) { faults++; return 1; } return A[i]; }
void xsArraySetInt(int a, int i, int v) { if (i < 0 || i >= length) faults++; else A[i] = v; }
int xsGetRandomNumberLH(int low, int high) { if (high <= low) { faults++; return low; } seed = (seed * 1103515245 + 12345) & 0x7fffffff; return low + (seed >> 8) % (high - low); }
"""


class Game:
    """`places(condition)` answers every "objects in area" question. `log` holds (second, trigger) for those that did something."""
    def __init__(self, folder, tick, seed=1, places=lambda c: False):
        folder = Path(folder); xs = next(folder.glob('*.xs')); self.tick, self.places = tick, places
        if folder not in LIBS:
            d = tempfile.mkdtemp(); (Path(d) / 't.cpp').write_text(STAND_INS + f'extern "C" void {tick}();\n' + xs.read_text())
            subprocess.run(['g++', '-shared', '-fPIC', '-o', f'{d}/lib.so', f'{d}/t.cpp'], check=True); LIBS[folder] = d
            READ[folder] = AoE2DEScenario.from_file(str(next((folder / 'out').glob('*.aoe2scenario'))))
        copy = tempfile.NamedTemporaryFile(suffix='.so', dir=LIBS[folder], delete=False).name; shutil.copy(f'{LIBS[folder]}/lib.so', copy)
        self.xs = ctypes.CDLL(copy); self.scenario = READ[folder]
        self.V, self.R = (ctypes.c_int * 256).in_dll(self.xs, 'V'), (ctypes.c_float * 400).in_dll(self.xs, 'R')
        self.faults = ctypes.c_int.in_dll(self.xs, 'faults'); ctypes.c_int.in_dll(self.xs, 'seed').value = seed
        self.names = {v.name: v.variable_id for v in self.scenario.trigger_manager.variables}
        self.triggers = self.scenario.trigger_manager.triggers; self.on = [bool(t.enabled) for t in self.triggers]
        self.now, self.log, self.winner = 0, [], None

    def __getitem__(self, name): return self.V[self.names[name]]

    def true(self, c):
        if c.condition_type == C.VARIABLE_VALUE: return self.V[c.variable] == c.quantity
        if c.condition_type == C.OBJECTS_IN_AREA: return self.places(c)
        return c.condition_type != C.PLAYER_DEFEATED

    def second(self):
        self.now += 1
        for i, t in enumerate(self.triggers):
            if not self.on[i] or not all(self.true(c) for c in t.conditions): continue
            if not t.looping: self.on[i] = False
            for e in t.effects:
                if e.effect_type == E.CHANGE_VARIABLE: self.V[e.variable] = e.quantity
                elif e.effect_type == E.SCRIPT_CALL and f'{self.tick}();' in e.message and len(e.message) < 100: getattr(self.xs, self.tick)()
                elif e.effect_type == E.DECLARE_VICTORY and self.winner is None: self.winner = int(e.source_player)
                elif (self.now, t.name) not in self.log: self.log.append((self.now, t.name))

    def times(self, name): return [s for s, n in self.log if n.startswith(name)]

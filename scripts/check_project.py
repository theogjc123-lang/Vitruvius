"""Check that the files of a scenario project agree with each other.

Usage: python scripts/check_project.py PROJECT_DIR      (needs AoE2ScenarioParser 0.9.9)
Reads the built .aoe2scenario back and compares it with the .xs and .per beside it.
A clean result means the pieces fit. Only the game can show that it plays well.
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_rms as chk
from AoE2ScenarioParser import settings
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario
settings.PRINT_STATUS_UPDATES = False
SCRIPT_CALL, ACTIVATE, DEACTIVATE = 55, 8, 9
nocomment = lambda s: re.sub(r'//[^\n]*', '', re.sub(r'/\*.*?\*/', '', s, flags=re.S))
squash = lambda s: re.sub(r'\s+', ' ', s).strip()


def check(folder):
    folder = Path(folder); bad, good = [], []
    def test(ok, what, why=''): (good if ok else bad).append(what if ok else f'{what}: {why}')
    built = sorted((folder / 'out').glob('*.aoe2scenario'))
    if len(built) != 1: return [f'expected one built scenario in out/, found {len(built)}'], good
    s = AoE2DEScenario.from_file(str(built[0])); tm = s.trigger_manager
    effects = [(t, e) for t in tm.triggers for e in t.effects]
    scripts = [(t, e.message) for t, e in effects if e.effect_type == SCRIPT_CALL] + [(t, c.xs_function) for t in tm.triggers for c in t.conditions if c.xs_function]
    allxs = nocomment('\n'.join(x for _, x in scripts))

    for f in sorted(folder.glob('*.xs')):
        src = f.read_text()
        test(any(squash(src) in squash(x) for _, x in scripts), f'{f.name} is inside the scenario, current version', 'the scenario holds an older copy or none; run build.py')
        names = {v.name: v.variable_id for v in tm.variables}
        for n, v in re.findall(r'const int VAR_(\w+) = (\d+)', src):
            test(names.get(n) == int(v), f'variable {n} = {v} in XS and scenario', f'the scenario says {names.get(n)}')
    known = {r['name'] for r in chk.table_rows('knowledge/xs/functions.csv')}
    own = set(re.findall(r'\b(?:void|int|float|bool|string|vector|rule)\s+(\w+)\s*\(', allxs))
    called = set(re.findall(r'\b([A-Za-z_]\w*)\s*\(', allxs)) - own - {'if', 'while', 'for', 'switch', 'return', 'vector'}
    test(called <= known, f'all {len(own)} own and {len(called)} built-in XS functions exist', f'unknown: {sorted(called - known)}')
    for t, x in scripts:
        if re.fullmatch(r'\s*\w+\(\s*[^)\s][^)]*\)\s*;?\s*', x): test(False, f'trigger "{t.name}"', 'calls XS with values directly, which fails silently; wrap it in a function')

    count, ids = len(tm.triggers), {v.variable_id for v in tm.variables}
    for t, e in effects:
        if e.effect_type in (ACTIVATE, DEACTIVATE): test(0 <= e.trigger_id < count, f'"{t.name}" points to a real trigger', e.trigger_id)
    used = {e.variable for _, e in effects if isinstance(e.variable, int) and e.variable >= 0} | {c.variable for t in tm.triggers for c in t.conditions if isinstance(c.variable, int) and c.variable >= 0}
    test(used <= ids, f'trigger variables {sorted(used)} are declared', f'undeclared: {sorted(used - ids)}')
    shown = {n for t in tm.triggers for n in re.findall(r'<(\w+)>', f'{t.description} {t.short_description}')}
    test(shown <= {v.name for v in tm.variables}, f'on-screen values {sorted(shown)} exist', f'missing: {sorted(shown - {v.name for v in tm.variables})}')

    objects = {r['id'] for r in chk.table_rows('knowledge/units/objects.csv') if 'DE' in r['versions'].split()}
    objects |= {r['id'] for r in chk.table_rows('knowledge/rms/object_constants.csv')} | {r['id'] for r in chk.table_rows('knowledge/units/conquerors_2000_unit_ids.csv')}
    placed = {u.unit_const for group in s.unit_manager.units for u in group} | {e.object_list_unit_id for _, e in effects if isinstance(e.object_list_unit_id, int) and e.object_list_unit_id >= 0}
    test(all(str(i) in objects for i in placed), f'object IDs {sorted(placed)} are in the tables', [i for i in sorted(placed) if str(i) not in objects])
    size = s.map_manager.map_size
    test(all(0 <= u.x < size and 0 <= u.y < size for g in s.unit_manager.units for u in g), f'every object is inside the {size} x {size} map', 'some are outside')

    commands = {r['command'] for r in chk.table_rows('knowledge/ai/commands.csv')} | {'defrule', 'defconst', 'and', 'or', 'not', 'true', 'false'}
    numbers = {r['name'] for r in chk.table_rows('knowledge/ai/strategic_numbers.csv')}
    for f in sorted(folder.glob('*.per')):
        src = f.read_text(); code = re.sub(r'"[^"]*"', '""', re.sub(r';[^\n]*', '', src))
        users = [p.player_id for p in s.player_manager.players if squash(p.ai_script or '') == squash(src)]
        test(bool(users), f'{f.name} is inside the scenario, for player {[int(u) for u in users]}', 'no player uses the current version')
        test(code.count('(') == code.count(')'), f'{f.name} has balanced brackets', 'they do not match')
        unknown = (set(re.findall(r'\(\s*([a-z][\w-]*)', code)) - commands) | (set(re.findall(r'\bsn-[\w-]+', code)) - numbers)
        test(not unknown, f'{f.name} uses known commands and strategic numbers', sorted(unknown))
    return bad, good


if __name__ == '__main__':
    bad, good = check(sys.argv[1])
    for g in good: print('  ok  ', g)
    for b in bad: print('  FAIL', b)
    print(f'{len(good)} checks passed, {len(bad)} failed'); sys.exit(bool(bad))

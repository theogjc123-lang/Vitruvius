"""Take a scenario apart into files you can read.
Usage: python scenario_to_text.py "My Scenario.aoe2scenario" OUTPUT_FOLDER
Needs: pip install AoE2ScenarioParser==0.9.9
"""
import sys
from pathlib import Path
from AoE2ScenarioParser.datasets.conditions import ConditionId
from AoE2ScenarioParser.datasets.effects import EffectId
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario


def convert(source, folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    scenario = AoE2DEScenario.from_file(str(source))
    lines, scripts = [], []
    for t in scenario.trigger_manager.triggers:
        lines.append(f"\nTRIGGER {t.trigger_id}: {t.name}  (on at start: {bool(t.enabled)}, looping: {bool(t.looping)})")
        for kind, parts, names, number in (("condition", t.conditions, ConditionId, "condition_type"),
                                           ("effect", t.effects, EffectId, "effect_type")):
            for part in parts:
                details = ", ".join(line.strip() for line in part.get_content_as_string().strip().splitlines())
                if isinstance(part.variable, int) and part.variable >= 0:       # the library's own text leaves these out
                    details += f", variable {part.variable}, value {part.quantity}"
                lines.append(f"  {kind} {names(getattr(part, number)).name}: {details}")
        scripts += [e.message for e in t.effects if e.effect_type == 55]      # 55 is a script call
        scripts += [c.xs_function for c in t.conditions if c.xs_function]
    (folder / "triggers.txt").write_text("\n".join(lines), encoding="utf-8")
    (folder / "scripts.xs").write_text("\n\n".join(scripts), encoding="utf-8")
    for player in scenario.player_manager.players:
        if player.ai_script:
            (folder / f"player {int(player.player_id)}.per").write_text(player.ai_script, encoding="utf-8")
    return folder


if __name__ == "__main__":
    print("Wrote", convert(sys.argv[1], sys.argv[2]))

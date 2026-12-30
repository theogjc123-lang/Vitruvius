"""Build out/Hold the Forum.aoe2scenario.

Setup:  pip install AoE2ScenarioParser==0.9.9
Run:    python build.py
"""
from pathlib import Path

from AoE2ScenarioParser import settings
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.terrains import TerrainId
from AoE2ScenarioParser.datasets.trigger_lists import ActionType, Comparison, DiplomacyState, ObjectType, Operation
from AoE2ScenarioParser.datasets.units import UnitInfo
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "Hold the Forum.aoe2scenario"
ROMANS, GOTHS = PlayerId.ONE, PlayerId.TWO

SCORE_TO_WIN = 300
FORUM = dict(area_x1=36, area_y1=36, area_x2=43, area_y2=43)   # 8 x 8 tiles in the middle of the 80 x 80 map
GOTH_CAMP = dict(area_x1=58, area_y1=34, area_x2=62, area_y2=45)
WAVE = [(UnitInfo.HUSKARL, 3), (UnitInfo.SPEARMAN, 4)]

# Name shown in the editor -> number. forum.xs uses the same numbers.
VARIABLES = {"ROMANS_IN": 0, "GOTHS_IN": 1, "ROMAN_SCORE": 2, "GOTH_SCORE": 3, "SEND_WAVE": 4}


def set_up_players(scenario):
    players = scenario.player_manager.players
    romans, goths = players[ROMANS], players[GOTHS]
    romans.civilization, goths.civilization = Civilization.ROMANS, Civilization.GOTHS
    for player in (romans, goths):
        player.architecture_set = player.civilization
        player.starting_age = StartingAge.CASTLE_AGE
        player.lock_civ = True
    romans.food, romans.wood, romans.gold, romans.stone = 600, 400, 400, 100
    romans.human, goths.human = True, False
    romans.set_player_diplomacy(GOTHS, DiplomacyState.ENEMY)
    goths.set_player_diplomacy(ROMANS, DiplomacyState.ENEMY)
    goths.set_custom_ai("Forum Goths", per_file_path=str(HERE / "Forum Goths.per"))


def draw_map(scenario):
    tiles, units = scenario.map_manager, scenario.unit_manager
    for tile in tiles.get_square_1d(FORUM["area_x1"], FORUM["area_y1"], FORUM["area_x2"], FORUM["area_y2"]):
        tile.terrain_id = TerrainId.ROAD
    for x in (35, 44):
        for y in (35, 44):
            units.add_unit(PlayerId.GAIA, OtherInfo.TORCH_A.ID, x + .5, y + .5)
    # The Romans start on the left of the map, the Goths on the right.
    units.add_unit(ROMANS, BuildingInfo.TOWN_CENTER.ID, 14, 40)
    units.add_unit(ROMANS, BuildingInfo.BARRACKS.ID, 20.5, 33.5)
    for y in range(37, 43):
        units.add_unit(ROMANS, UnitInfo.VILLAGER_MALE.ID, 18.5, y + .5)
    for x in (30, 31):
        for y in range(37, 43):
            units.add_unit(ROMANS, UnitInfo.LEGIONARY.ID, x + .5, y + .5)
    units.add_unit(GOTHS, BuildingInfo.TOWN_CENTER.ID, 68, 40)
    units.add_unit(GOTHS, BuildingInfo.BARRACKS.ID, 66.5, 32.5)


def add_triggers(scenario):
    tm = scenario.trigger_manager
    var = {name: tm.add_variable(name, number).variable_id for name, number in VARIABLES.items()}

    # First in the list: the whole of forum.xs, so that later triggers can call it.
    scenario.xs_manager.initialise_xs_trigger()
    scenario.xs_manager.add_script(xs_file_path=str(HERE / "forum.xs"))

    # This trigger never completes (Gaia cannot be defeated), so its text stays on screen.
    text = f"Hold the Forum alone.\nFirst to {SCORE_TO_WIN} wins.\nRomans: <ROMAN_SCORE>\nGoths: <GOTH_SCORE>"
    board = tm.add_trigger("Scoreboard", description=text, short_description=text,
                           display_as_objective=True, display_on_screen=True, mute_objectives=True)
    board.new_condition.player_defeated(source_player=PlayerId.GAIA)

    # The game checks triggers from top to bottom once a second, so the order below matters:
    # clear, look, then count.
    clear = tm.add_trigger("Clear Forum", looping=True)
    for name in ("ROMANS_IN", "GOTHS_IN"):
        clear.new_effect.change_variable(quantity=0, operation=Operation.SET, variable=var[name])
    for player, name in ((ROMANS, "ROMANS_IN"), (GOTHS, "GOTHS_IN")):
        look = tm.add_trigger(f"Look {name}", looping=True)
        look.new_condition.objects_in_area(quantity=1, source_player=player, object_type=ObjectType.MILITARY, **FORUM)
        look.new_effect.change_variable(quantity=1, operation=Operation.SET, variable=var[name])
    tick = tm.add_trigger("Tick", looping=True)
    tick.new_effect.script_call(message="void _forumTick() {\n    forumTick();\n}")

    wave = tm.add_trigger("Gothic wave", looping=True)
    wave.new_condition.variable_value(quantity=1, variable=var["SEND_WAVE"], comparison=Comparison.EQUAL)
    wave.new_effect.change_variable(quantity=0, operation=Operation.SET, variable=var["SEND_WAVE"])
    y = GOTH_CAMP["area_y1"]
    for unit, count in WAVE:
        for _ in range(count):
            y += 1
            wave.new_effect.create_object(object_list_unit_id=unit.ID, source_player=GOTHS, location_x=60, location_y=y)
    wave.new_effect.task_object(source_player=GOTHS, object_type=ObjectType.MILITARY, location_x=40, location_y=40,
                                action_type=ActionType.ATTACK_MOVE, **GOTH_CAMP)

    for player, name, line in ((ROMANS, "ROMAN_SCORE", "The Forum stands. Roma invicta!"),
                               (GOTHS, "GOTH_SCORE", "The Forum has fallen to the Goths.")):
        win = tm.add_trigger(f"Win {name}")
        win.new_condition.variable_value(quantity=SCORE_TO_WIN, variable=var[name], comparison=Comparison.LARGER_OR_EQUAL)
        win.new_effect.send_chat(source_player=ROMANS, message=line)
        win.new_effect.declare_victory(source_player=player, enabled=1)


def main():
    settings.PRINT_STATUS_UPDATES = False
    scenario = AoE2DEScenario.from_default()
    scenario.xs_manager.xs_check.raise_on_error = True      # stop if the XS checker finds a fault
    set_up_players(scenario)
    draw_map(scenario)
    add_triggers(scenario)
    OUT.parent.mkdir(exist_ok=True)
    scenario.write_to_file(str(OUT))
    print("Built", OUT.name)


if __name__ == "__main__":
    main()

"""Build out/The Flame of Vesta.aoe2scenario.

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
from AoE2ScenarioParser.datasets.trigger_lists import (ActionType, ColorMood, Comparison, DiplomacyState, ObjectType, Operation,
                                                       VictoryCondition)
from AoE2ScenarioParser.datasets.units import UnitInfo
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "The Flame of Vesta.aoe2scenario"
GAIA, YOU, ROBBERS = PlayerId.GAIA, PlayerId.ONE, PlayerId.TWO
VESTAL, TORCH = UnitInfo.VILLAGER_FEMALE.ID, OtherInfo.TORCH_A.ID

SIZE = 60
box = lambda x1, y1, x2, y2: dict(area_x1=x1, area_y1=y1, area_x2=x2, area_y2=y2)
HEARTH = box(28, 28, 32, 32)                          # stand here to feed the fire
FIRE = [(30, 30), (29, 29), (31, 31), (29, 31), (31, 29)]      # the torches, in the order they are lit
GATES = {1: (6, 30), 2: (53, 30)}                     # where the first and the second band come out of the dark
BAND = [UnitInfo.MILITIA] * 3 + [UnitInfo.SPEARMAN]

# Name shown in the editor -> number. flame.xs uses the same numbers.
# 0, 2 and 3 belonged to things that are gone. A gap does no harm, and the rest keep their numbers.
VARIABLES = {"KEEPER": 1, "ROBBERS": 4, "ENDING": 5, "FIRE": 6}


def set_up_players(scenario):
    manager = scenario.player_manager
    manager.active_players = 2
    scenario.option_manager.victory_condition = VictoryCondition.CUSTOM      # only the triggers decide
    for number, name in ((YOU, "The House of Vesta"), (ROBBERS, "Robbers")):
        player = manager.players[number]
        player.civilization = player.architecture_set = Civilization.ROMANS
        player.starting_age, player.lock_civ = StartingAge.FEUDAL_AGE, True
        player.tribe_name, player.human = name, number == YOU
        player.food = player.wood = player.gold = player.stone = 0
        player.set_player_diplomacy(ROBBERS if number == YOU else YOU, DiplomacyState.ENEMY)
    manager.players[YOU].food, manager.players[YOU].wood = 200, 200
    manager.players[ROBBERS].set_custom_ai("Robbers", per_file_path=str(HERE / "Robbers.per"))
    manager.players[YOU].initial_player_view_x = manager.players[YOU].initial_player_view_y = 30


def draw_the_temple(scenario):
    tiles, units = scenario.map_manager, scenario.unit_manager
    add = lambda player, thing, x, y: units.add_unit(player, thing.ID, x + .5, y + .5)
    tiles.map_size = SIZE
    for x in range(SIZE):
        for y in range(SIZE):
            near = max(abs(x - 30), abs(y - 30))
            tiles.get_tile(x, y).terrain_id = TerrainId.ROAD if near <= 2 else TerrainId.GRASS_1
            # Two sacred woods, north-west and south-east of the hearth.
            if 20 <= x <= 40 and (12 <= y <= 14 or 46 <= y <= 48): add(GAIA, OtherInfo.TREE_OAK, x, y)
    for x, y in FIRE[:3]: add(GAIA, OtherInfo.TORCH_A, x, y)
    for x, y in ((35, 18), (25, 42)): units.add_unit(YOU, BuildingInfo.LUMBER_CAMP.ID, x, y)
    units.add_unit(YOU, BuildingInfo.HOUSE.ID, 40, 25)
    units.add_unit(YOU, BuildingInfo.BARRACKS.ID, 38.5, 36.5)
    add(YOU, BuildingInfo.WATCH_TOWER, 23, 30); add(YOU, BuildingInfo.WATCH_TOWER, 37, 30)
    for x in range(26, 32): units.add_unit(YOU, VESTAL, x + .5, 24.5)
    for x in range(27, 31): add(YOU, UnitInfo.MAN_AT_ARMS, x, 36)
    # A player who owns nothing is defeated, so the robbers keep a hut in a far corner.
    units.add_unit(ROBBERS, BuildingInfo.HOUSE.ID, 4, 4)


def add_triggers(scenario):
    tm = scenario.trigger_manager
    var = {name: tm.add_variable(name, number).variable_id for name, number in VARIABLES.items()}
    scenario.xs_manager.initialise_xs_trigger()
    scenario.xs_manager.add_script(xs_file_path=str(HERE / "flame.xs"))

    def put(trigger, name, value):
        trigger.new_effect.change_variable(quantity=value, operation=Operation.SET, variable=var[name])

    def when(trigger, name, value):
        trigger.new_condition.variable_value(quantity=value, variable=var[name], comparison=Comparison.EQUAL)

    def say(trigger, text):
        trigger.new_effect.send_chat(source_player=YOU, message=text)

    # This trigger never completes (Gaia cannot be defeated), so its text stays on screen.
    text = "Keep the flame alive until dawn."
    board = tm.add_trigger("Orders", description=text, short_description=text,
                           display_as_objective=True, display_on_screen=True, mute_objectives=True)
    board.new_condition.player_defeated(source_player=GAIA)
    night = tm.add_trigger("Nightfall")
    night.new_effect.change_color_mood(quantity=2, color_mood=ColorMood.NIGHT)

    # Checked from top to bottom once a second: who stands at the hearth, then the script, then the answers.
    empty = tm.add_trigger("Nobody at the hearth", looping=True)
    put(empty, "KEEPER", 0)
    # Any civilian counts. A villager who has cut wood carries another object number, so a number would miss her.
    keeper = tm.add_trigger("Somebody at the hearth", looping=True)
    keeper.new_condition.objects_in_area(quantity=1, object_type=ObjectType.CIVILIAN, source_player=YOU, **HEARTH)
    put(keeper, "KEEPER", 1)
    tick = tm.add_trigger("Tick", looping=True)
    tick.new_effect.script_call(message="void _flameTick() {\n    flameTick();\n}")

    # The fire shows itself: one torch when it is nearly out, five when it roars.
    for torches in range(1, len(FIRE) + 1):
        fire = tm.add_trigger(f"Fire of {torches}", looping=True)
        when(fire, "FIRE", torches); put(fire, "FIRE", 0)
        fire.new_effect.remove_object(object_list_unit_id=TORCH, source_player=GAIA, **HEARTH)
        for x, y in FIRE[:torches]: fire.new_effect.create_object(object_list_unit_id=TORCH, source_player=GAIA, location_x=x, location_y=y)

    for bands in (1, 2):
        come = tm.add_trigger(f"Robbers, {bands} of 2", looping=True)
        when(come, "ROBBERS", bands); put(come, "ROBBERS", 0)
        for gate in range(1, bands + 1):
            x, y = GATES[gate]
            for i, unit in enumerate(BAND):
                come.new_effect.create_object(object_list_unit_id=unit.ID, source_player=ROBBERS, location_x=x + i % 2, location_y=y + i // 2)
            come.new_effect.task_object(source_player=ROBBERS, object_type=ObjectType.MILITARY, action_type=ActionType.ATTACK_MOVE,
                                        location_x=30, location_y=30, **box(x, y, x + 1, y + 1))

    dawn = tm.add_trigger("Dawn")
    when(dawn, "ENDING", 1)
    dawn.new_effect.change_color_mood(quantity=4, color_mood=ColorMood.DEFAULT)
    say(dawn, "Dawn. Rome never knew how near it was.")
    dawn.new_effect.declare_victory(source_player=YOU, enabled=1)
    out = tm.add_trigger("The fire is out")
    when(out, "ENDING", 2)
    out.new_effect.remove_object(object_list_unit_id=TORCH, source_player=GAIA, **HEARTH)
    say(out, "The hearth is cold. In Rome, people are waking from bad dreams.")
    out.new_effect.declare_victory(source_player=ROBBERS, enabled=1)


def write_story(scenario):
    m = scenario.message_manager
    m.instructions = ("The fire of Vesta must never go out. Tonight there are six of you, a few guards, and men in the dark who have heard "
                      "of the temple silver. Keep the flame alive until dawn.")
    m.hints = "1. Watch the torches: five is a strong fire, one is nearly out.\n2. A woman on the paved square feeds it with your wood.\n3. The robbers come from the south-west, and later also from the north-east."


def main():
    settings.PRINT_STATUS_UPDATES = False
    scenario = AoE2DEScenario.from_default()
    scenario.xs_manager.xs_check.raise_on_error = True      # stop if the XS checker finds a fault
    set_up_players(scenario)
    draw_the_temple(scenario)
    add_triggers(scenario)
    write_story(scenario)
    OUT.parent.mkdir(exist_ok=True)
    scenario.write_to_file(str(OUT))
    print("Built", OUT.name)


if __name__ == "__main__":
    main()

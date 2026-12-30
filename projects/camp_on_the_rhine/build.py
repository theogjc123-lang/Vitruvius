"""Build out/Camp on the Rhine.aoe2scenario.

Setup:  pip install AoE2ScenarioParser==0.9.9
Run:    python build.py
"""
import random
from pathlib import Path

from AoE2ScenarioParser import settings
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.terrains import TerrainId
from AoE2ScenarioParser.datasets.trigger_lists import (ActionType, ColorMood, Comparison, DiplomacyState,
                                                       ObjectType, Operation)
from AoE2ScenarioParser.datasets.units import UnitInfo
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "Camp on the Rhine.aoe2scenario"
ROMANS, TRIBES, GAIA = PlayerId.ONE, PlayerId.TWO, PlayerId.GAIA

SIZE, CAMP, WALL = 100, 50, 11           # the camp is a square around tile 50, 50; its wall is 11 tiles out
RIVER, BANK = 34, 37                     # x + y below these: water, then shore. The west corner is the Rhine
VILLAGE = (86, 50)
WATCH_HILL = dict(area_x1=54, area_y1=28, area_x2=57, area_y2=31)
PRICE = 200                              # Tribes.per decides; this is only the text on the screen
# The first tile of each band's 2 x 2 square, and the name the player hears.
SIDES = {1: ((88, 10), "north"), 2: ((88, 88), "east"), 3: ((10, 88), "south")}
BAND = [UnitInfo.MAN_AT_ARMS, UnitInfo.MAN_AT_ARMS, UnitInfo.SPEARMAN, UnitInfo.ARCHER]

# Name shown in the editor -> number. camp.xs uses the same numbers.
VARIABLES = {"NIGHT": 0, "SECONDS": 1, "SUNSET": 2, "SUNRISE": 3, "RAID": 4, "WON": 5,
             "BOUGHT": 6, "WATCHER": 7, "WARNING": 8}
SUNSET_EVENT, SUNRISE_EVENT, BRIBE_EVENT = 1, 2, 3      # Tribes.per uses the same numbers
BRIBE_SIGNAL = 1


def line(x1, y1, x2, y2):
    n = max(abs(x2 - x1), abs(y2 - y1))
    return [(round(x1 + (x2 - x1) * i / n), round(y1 + (y2 - y1) * i / n)) for i in range(n + 1)]


def tracks():
    """Every tile within two steps of a path from the camp to the village or to a raiders' clearing."""
    ends = [VILLAGE] + [corner for corner, _ in SIDES.values()]
    middle = {tile for x, y in ends for tile in line(CAMP, CAMP, x, y)}
    return {(x + i, y + j) for x, y in middle for i in range(-2, 3) for j in range(-2, 3)}


def set_up_players(scenario):
    players = scenario.player_manager.players
    romans, tribes = players[ROMANS], players[TRIBES]
    romans.civilization = romans.architecture_set = Civilization.ROMANS
    tribes.civilization = tribes.architecture_set = Civilization.GOTHS
    for player in (romans, tribes):
        player.starting_age, player.lock_civ = StartingAge.CASTLE_AGE, True
    romans.tribe_name, tribes.tribe_name = "The Legion", "The Tribes"
    romans.food, romans.wood, romans.gold, romans.stone = 500, 500, 200, 200
    romans.human, tribes.human = True, False
    romans.initial_player_view_x = romans.initial_player_view_y = CAMP
    romans.set_player_diplomacy(TRIBES, DiplomacyState.ENEMY)
    tribes.set_player_diplomacy(ROMANS, DiplomacyState.ENEMY)
    tribes.set_custom_ai("Tribes", per_file_path=str(HERE / "Tribes.per"))


def draw_ground(scenario):
    tiles, dice, paths = scenario.map_manager, random.Random(9), tracks()      # the same forest every time
    tiles.map_size = SIZE
    for x in range(SIZE):
        for y in range(SIZE):
            river = x + y
            if river < RIVER: terrain = TerrainId.WATER_SHALLOW
            elif river < BANK: terrain = TerrainId.BEACH
            elif max(abs(x - CAMP), abs(y - CAMP)) < WALL: terrain = TerrainId.DIRT_2
            elif (x, y) in paths: terrain = TerrainId.DIRT_MUD
            else: terrain = dice.choice((TerrainId.GRASS_1, TerrainId.GRASS_1, TerrainId.GRASS_3))
            tiles.get_tile(x, y).terrain_id = terrain
    tiles.set_elevation(2, *WATCH_HILL.values())
    return paths


def place_objects(scenario, paths):
    units, dice = scenario.unit_manager, random.Random(16)
    add = lambda player, thing, x, y: units.add_unit(player, thing.ID, x + .5, y + .5)
    add_building = lambda player, thing, x, y: units.add_unit(player, thing.ID, x, y)       # x, y is the middle

    # The camp: a palisade with a gap of three tiles in the middle of every side.
    for x in range(CAMP - WALL, CAMP + WALL + 1):
        for y in range(CAMP - WALL, CAMP + WALL + 1):
            if max(abs(x - CAMP), abs(y - CAMP)) == WALL and min(abs(x - CAMP), abs(y - CAMP)) > 1:
                add(ROMANS, BuildingInfo.PALISADE_WALL, x, y)
    headquarters = add_building(ROMANS, BuildingInfo.TOWN_CENTER, CAMP, CAMP).reference_id
    add_building(ROMANS, BuildingInfo.BARRACKS, 55.5, 44.5)
    add_building(ROMANS, BuildingInfo.ARCHERY_RANGE, 55.5, 55.5)
    add_building(ROMANS, BuildingInfo.MARKET, 50, 57)          # without a market nobody can send tribute
    for x, y in ((43, 43), (43, 46), (43, 54), (43, 57)): add_building(ROMANS, BuildingInfo.HOUSE, x, y)
    for x, y in ((58, 41), (58, 58), (41, 58)): add(ROMANS, BuildingInfo.WATCH_TOWER, x, y)
    for x in range(47, 53): add(ROMANS, UnitInfo.VILLAGER_MALE, x, 46)
    for y in range(47, 53):
        add(ROMANS, UnitInfo.LONG_SWORDSMAN, 54, y)
        if y % 2: add(ROMANS, UnitInfo.ARCHER, 53, y)
    for x, y in ((54, 28), (57, 28), (54, 31), (57, 31)): add(GAIA, OtherInfo.FLAG_A, x, y)     # Gaia's, so that a flag is never taken for a watcher
    # Food, gold and stone between the camp and the river, on the safer side.
    for x in range(33, 36):
        for y in (44, 45): add(GAIA, OtherInfo.FORAGE_BUSH, x, y)
        add(GAIA, OtherInfo.GOLD_MINE, x, 50)
        add(GAIA, OtherInfo.STONE_MINE, x, 55)

    # The village the raiders come home to.
    vx, vy = VILLAGE
    village = add_building(TRIBES, BuildingInfo.TOWN_CENTER, vx, vy).reference_id
    for y in (42, 58): add_building(TRIBES, BuildingInfo.HOUSE, vx + 4, y)
    for y in (45, 55): add(TRIBES, BuildingInfo.WATCH_TOWER, vx - 4, y)
    for y in range(47, 53): add(TRIBES, UnitInfo.SPEARMAN, vx - 4, y)

    # The forest: thick, but never on a path, by the river, near the camp or in the village.
    for x in range(1, SIZE - 1):
        for y in range(1, SIZE - 1):
            open_ground = ((x, y) in paths or x + y < BANK + 4 or max(abs(x - CAMP), abs(y - CAMP)) < 19
                           or max(abs(x - vx), abs(y - vy)) < 11 or (50 < x < 62 and 24 < y < 36))
            clearing = any(abs(x - cx) < 6 and abs(y - cy) < 6 for (cx, cy), _ in SIDES.values())
            if not open_ground and not clearing and dice.random() < .3: add(GAIA, OtherInfo.TREE_PINE_FOREST, x, y)
    return headquarters, village


def add_triggers(scenario, headquarters, village):
    tm = scenario.trigger_manager
    var = {name: tm.add_variable(name, number).variable_id for name, number in VARIABLES.items()}
    scenario.xs_manager.initialise_xs_trigger()
    scenario.xs_manager.add_script(xs_file_path=str(HERE / "camp.xs"))

    def put(trigger, name, value):
        trigger.new_effect.change_variable(quantity=value, operation=Operation.SET, variable=var[name])

    def when(trigger, name, value, comparison=Comparison.EQUAL):
        trigger.new_condition.variable_value(quantity=value, variable=var[name], comparison=comparison)

    def say(trigger, text):
        trigger.new_effect.send_chat(source_player=ROMANS, message=text)

    # This trigger never completes (Gaia cannot be defeated), so its text stays on screen.
    text = ("Hold the camp until the fifth sunrise.\nNight: <NIGHT> of 5\nNext sunset or sunrise in: <SECONDS>\n"
            "Do not lose the headquarters (your Town Center).\nOr end it early: burn the headquarters of the village.\n"
            f"Tribute {PRICE} gold to the Tribes before dark: half of them stay at home.\n"
            "Keep a man on the flagged hill: he will see where they gather.")
    board = tm.add_trigger("Orders", description=text, short_description=text,
                           display_as_objective=True, display_on_screen=True, mute_objectives=True)
    board.new_condition.player_defeated(source_player=GAIA)

    # The game checks triggers from top to bottom once a second: look first, then the clock, then those that answer it.
    # The AI needs a moment to lower its signal. This trigger therefore fires once, and is made ready
    # again only when the signal is down; otherwise one payment could buy two nights.
    bribe = tm.add_trigger("Bribe taken")
    bribe.new_condition.ai_signal(ai_signal=BRIBE_SIGNAL)
    put(bribe, "BOUGHT", 1)
    bribe.new_effect.ai_script_goal(ai_script_goal=BRIBE_EVENT)
    ready = tm.add_trigger("Ready for the next bribe", looping=True)
    ready.new_condition.ai_signal(ai_signal=BRIBE_SIGNAL, inverted=1)
    ready.new_effect.activate_trigger(trigger_id=bribe.trigger_id)
    clear = tm.add_trigger("Clear the hill", looping=True)
    put(clear, "WATCHER", 0)
    look = tm.add_trigger("Look at the hill", looping=True)
    look.new_condition.objects_in_area(quantity=1, source_player=ROMANS, **WATCH_HILL)
    put(look, "WATCHER", 1)

    tick = tm.add_trigger("Tick", looping=True)
    tick.new_effect.script_call(message="void _campTick() {\n    campTick();\n}")

    for number, (_, name) in SIDES.items():
        warning = tm.add_trigger(f"Seen in the {name}", looping=True)
        when(warning, "WARNING", number); put(warning, "WARNING", 0)
        say(warning, f"From the hill: torches in the {name}! The first of them will come from there.")

    dusk = tm.add_trigger("Sunset", looping=True)
    when(dusk, "SUNSET", 1); put(dusk, "SUNSET", 0)
    dusk.new_effect.change_color_mood(quantity=8, color_mood=ColorMood.NIGHT)
    dusk.new_effect.ai_script_goal(ai_script_goal=SUNSET_EVENT)
    say(dusk, "Sunset. Every man inside the wall!")

    dawn = tm.add_trigger("Sunrise", looping=True)
    when(dawn, "SUNRISE", 1); put(dawn, "SUNRISE", 0)
    dawn.new_effect.change_color_mood(quantity=8, color_mood=ColorMood.DEFAULT)
    dawn.new_effect.ai_script_goal(ai_script_goal=SUNRISE_EVENT)
    say(dawn, "Sunrise. The tribes are going home, and the supply boat has landed.")

    for number, ((x, y), name) in SIDES.items():
        raid = tm.add_trigger(f"Raid from the {name}", looping=True)
        when(raid, "RAID", number); put(raid, "RAID", 0)
        for i, unit in enumerate(BAND):
            raid.new_effect.create_object(object_list_unit_id=unit.ID, source_player=TRIBES, location_x=x + i % 2, location_y=y + i // 2)
        raid.new_effect.task_object(source_player=TRIBES, object_type=ObjectType.MILITARY, action_type=ActionType.ATTACK_MOVE,
                                    location_x=CAMP, location_y=CAMP, area_x1=x, area_y1=y, area_x2=x + 1, area_y2=y + 1)

    won = tm.add_trigger("Fifth sunrise")
    when(won, "WON", 1)
    burned = tm.add_trigger("Village burned")
    burned.new_condition.destroy_object(unit_object=village)
    for trigger, words in ((won, "Five nights, and the eagle still stands."), (burned, "Their village burns. No one will come tonight.")):
        say(trigger, words)
        trigger.new_effect.declare_victory(source_player=ROMANS, enabled=1)
    lost = tm.add_trigger("Headquarters lost")
    lost.new_condition.destroy_object(unit_object=headquarters)
    say(lost, "The headquarters is lost. The river takes what is left.")
    lost.new_effect.declare_victory(source_player=TRIBES, enabled=1)


def write_story(scenario):
    m = scenario.message_manager
    m.instructions = ("The far bank of the Rhine. Your camp is one day old. By day the forest is silent. By night it is not. "
                      "Hold for five nights, and the legion will follow you across.")
    m.hints = ("1. You have three minutes before the first sunset. Close the gaps in the wall.\n2. Each night brings one band more.\n"
               "3. On the fourth night they come from more than one side.\n4. By night their village is nearly empty.\n"
               "5. Not every chieftain hates you. Some only like gold.\n6. An unwatched hill tells no tales.")


def main():
    settings.PRINT_STATUS_UPDATES = False
    scenario = AoE2DEScenario.from_default()
    scenario.xs_manager.xs_check.raise_on_error = True      # stop if the XS checker finds a fault
    set_up_players(scenario)
    paths = draw_ground(scenario)
    add_triggers(scenario, *place_objects(scenario, paths))
    write_story(scenario)
    OUT.parent.mkdir(exist_ok=True)
    scenario.write_to_file(str(OUT))
    print("Built", OUT.name)


if __name__ == "__main__":
    main()

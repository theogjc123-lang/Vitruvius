"""Build out/Escape from Plataea.aoe2scenario.

Setup:  pip install AoE2ScenarioParser==0.9.9
Run:    python build.py
The story follows Thucydides, Peloponnesian War 3.20-24.
"""
import random
from pathlib import Path

from AoE2ScenarioParser import settings
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.terrains import TerrainId
from AoE2ScenarioParser.datasets.trigger_lists import (ActionType, Attribute, ColorMood, Comparison, DiplomacyState,
                                                       ObjectType, Operation)
from AoE2ScenarioParser.datasets.units import UnitInfo
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "Escape from Plataea.aoe2scenario"
PLATAEANS, BESIEGERS, GAIA = PlayerId.ONE, PlayerId.TWO, PlayerId.GAIA

# Everything is a set of square rings around the middle of the town.
SIZE, CX, CY = 120, 44, 60
TOWN, DITCH, INNER, MIDDLE, OUTER, OUTER_DITCH = 10, (14, 15), 19, 21, 23, (26, 27)
BRICKS, MEN_NEEDED, LADDER_WOOD = 30, 14, 200

box = lambda x1, y1, x2, y2: dict(area_x1=x1, area_y1=y1, area_x2=x2, area_y2=y2)
COUNTING_PLACE = box(41, 42, 47, 44)      # outside the town ditch, under the besiegers' wall
PATROL_ABOVE = box(39, 38, 49, 40)
PATROL_START = box(30, 38, 33, 40)
FOOT_OF_WALL = box(60, 57, 62, 63)
FAR_SIDE = box(26, 55, 28, 65)            # opposite the crossing
SIGNAL_HILL = box(43, 64, 45, 66)
RESERVE_CAMP = box(40, 92, 48, 95)
THEBANS = box(108, 6, 116, 8)
HILLS = box(104, 36, 116, 50)
BREACH = range(59, 62)
AT_BREACH = dict(location_x=73, location_y=60)

# Name shown in the editor -> number. plataea.xs uses the same numbers.
VARIABLES = {"PHASE": 0, "WATCHER": 1, "PATROL": 2, "BRICKS": 3, "ALARM": 4, "SORTIE": 5, "BEACONS": 6,
             "SEND_RESERVE": 7, "SEND_THEBANS": 8, "LOST": 9}


def ring(r):
    """Every tile of the square ring r tiles from the middle of the town."""
    return [(x, y) for x in range(CX - r, CX + r + 1) for y in range(CY - r, CY + r + 1)
            if max(abs(x - CX), abs(y - CY)) == r]


def line(x1, y1, x2, y2):
    n = max(abs(x2 - x1), abs(y2 - y1))
    return [(round(x1 + (x2 - x1) * i / n), round(y1 + (y2 - y1) * i / n)) for i in range(n + 1)]


def set_up_players(scenario):
    players = scenario.player_manager.players
    plataeans, besiegers = players[PLATAEANS], players[BESIEGERS]
    for player in (plataeans, besiegers):
        player.civilization = player.architecture_set = Civilization.BYZANTINES
        player.starting_age, player.lock_civ = StartingAge.FEUDAL_AGE, True
    plataeans.tribe_name, besiegers.tribe_name = "Plataeans", "Besiegers"
    plataeans.food, plataeans.wood, plataeans.gold, plataeans.stone = 600, 0, 0, 0
    plataeans.human, besiegers.human = True, False
    plataeans.disabled_buildings = [BuildingInfo.BARRACKS.ID, BuildingInfo.ARCHERY_RANGE.ID, BuildingInfo.STABLE.ID]
    plataeans.initial_player_view_x, plataeans.initial_player_view_y = CX, CY
    # Neutral at first: the towers hold their fire until the alarm.
    plataeans.set_player_diplomacy(BESIEGERS, DiplomacyState.NEUTRAL)
    besiegers.set_player_diplomacy(PLATAEANS, DiplomacyState.NEUTRAL)
    besiegers.set_custom_ai("Besiegers", per_file_path=str(HERE / "Besiegers.per"))


def draw_ground(scenario):
    tiles, dice = scenario.map_manager, random.Random(429)      # the same patches of snow every time
    tiles.map_size = SIZE

    def paint(places, terrain):
        for x, y in places: tiles.get_tile(x, y).terrain_id = terrain
    paint([(x, y) for x in range(SIZE) for y in range(SIZE)], TerrainId.GRASS_DRY)
    for _ in range(70):
        x, y, r = dice.randrange(SIZE), dice.randrange(SIZE), dice.randint(1, 4)
        paint([(i, j) for i in range(max(0, x - r), min(SIZE, x + r)) for j in range(max(0, y - r), min(SIZE, y + r))
               if (i - x) ** 2 + (j - y) ** 2 < r * r], TerrainId.SNOW_LIGHT)
    for r in (20, 21, 22): paint(ring(r), TerrainId.DIRT_MUD)
    for r in DITCH + OUTER_DITCH: paint(ring(r), TerrainId.SHALLOWS)
    for road in ((72, 60, 82, 34), (82, 34, 112, 7), (92, 25, 106, 40), (72, 66, 95, 93), (95, 93, 118, 118)):
        paint(line(*road), TerrainId.ROAD_BROKEN)
    tiles.set_elevation(2, HILLS["area_x1"], HILLS["area_y1"], HILLS["area_x2"], HILLS["area_y2"])


def place_objects(scenario):
    units, made = scenario.unit_manager, {}
    add = lambda player, thing, x, y: units.add_unit(player, thing.ID, x + .5, y + .5)

    # The town: a wall with three openings.
    openings = {(CX + TOWN, y) for y in BREACH} | {(CX - TOWN, y) for y in BREACH} | {(x, CY - TOWN) for x in (43, 44, 45)}
    for x, y in ring(TOWN):
        if (x, y) not in openings: add(PLATAEANS, BuildingInfo.STONE_WALL, x, y)
    for x, y in ((38, 54), (38, 66), (50, 54), (50, 66), (41, 53)):
        units.add_unit(PLATAEANS, BuildingInfo.HOUSE.ID, x, y)
    units.add_unit(PLATAEANS, BuildingInfo.LUMBER_CAMP.ID, 38, 60)
    for x in (35, 36):
        for y in range(56, 65): add(GAIA, OtherInfo.TREE_OAK, x, y)
    for y in range(57, 63): add(PLATAEANS, UnitInfo.VILLAGER_MALE, 41, y)

    # Those who go: twelve light-armed men, then spearmen and archers. Those who stay: skirmishers.
    for x in (48, 49):
        for y in range(57, 63): add(PLATAEANS, UnitInfo.MILITIA, x, y)
    for y in range(56, 64): add(PLATAEANS, UnitInfo.SPEARMAN, 47, y)
    for y in range(57, 63): add(PLATAEANS, UnitInfo.ARCHER, 46, y)
    for x in range(40, 48): add(PLATAEANS, UnitInfo.SKIRMISHER, x, 68)
    for x, y in ((43, 64), (45, 64), (43, 66), (45, 66)): add(GAIA, OtherInfo.TORCH_A, x, y)
    for x, y in ((41, 42), (47, 42), (60, 57), (60, 63), (26, 55), (26, 65)): add(GAIA, OtherInfo.FLAG_A, x, y)     # Gaia's, so that a flag is never counted as a man

    # The besiegers' double wall, closed off on both sides of the crossing by the two towers.
    walls = {(x, y): add(BESIEGERS, BuildingInfo.STONE_WALL, x, y) for r in (INNER, OUTER) for x, y in ring(r)}
    made["inner"] = [walls[CX + INNER, y].reference_id for y in BREACH]
    made["outer"] = [walls[CX + OUTER, y].reference_id for y in BREACH]
    made["towers"], made["sentinels"] = [], []
    for y, posts in ((55, (56, 57)), (65, (63, 64))):
        made["towers"].append(add(BESIEGERS, BuildingInfo.WATCH_TOWER, 65, y).reference_id)
        for x in (64, 66): add(BESIEGERS, BuildingInfo.STONE_WALL, x, y)
        for post in posts:
            for x in (64, 66): made["sentinels"].append(add(BESIEGERS, UnitInfo.MILITIA, x, post).reference_id)
    for x, y in ((65, 45), (65, 75), (23, 45), (23, 60), (23, 75), (34, 39), (54, 39), (34, 81), (44, 81), (54, 81)):
        add(BESIEGERS, BuildingInfo.WATCH_TOWER, x, y)
    for x in range(30, 33): add(BESIEGERS, UnitInfo.SPEARMAN, x, 39)
    for x in range(41, 47):
        for y in (93, 94): add(BESIEGERS, UnitInfo.SPEARMAN, x, y)
    # Horsemen watch the Athens road, where any sensible man would run.
    for x in range(94, 97):
        for y in (92, 95): add(BESIEGERS, UnitInfo.SCOUT_CAVALRY, x, y)

    # A wood stands between the crossing and the hills, so the way leads along the Thebes road.
    for x in range(84, 88):
        for y in range(38, 85): add(GAIA, OtherInfo.TREE_OAK, x, y)
    for x, y in ((104, 36), (116, 36), (104, 50), (116, 50)): add(GAIA, OtherInfo.FLAG_B, x, y)
    add(PLATAEANS, OtherInfo.MAP_REVEALER, 110, 43)
    return made


def add_triggers(scenario, made):
    tm = scenario.trigger_manager
    var = {name: tm.add_variable(name, number).variable_id for name, number in VARIABLES.items()}
    scenario.xs_manager.initialise_xs_trigger()
    scenario.xs_manager.add_script(xs_file_path=str(HERE / "plataea.xs"))

    def put(trigger, name, value):
        trigger.new_effect.change_variable(quantity=value, operation=Operation.SET, variable=var[name])

    def when(trigger, name, value, comparison=Comparison.EQUAL):
        trigger.new_condition.variable_value(quantity=value, variable=var[name], comparison=comparison)

    def say(trigger, text):
        trigger.new_effect.send_chat(source_player=PLATAEANS, message=text)

    def call(trigger, function):      # each call sits in a small function with a name of its own
        trigger.new_effect.script_call(message=f"void _{function}() {{\n    {function}();\n}}")

    # Objectives. They never complete (Gaia cannot be defeated); the story switches them on and off.
    def board(name, text, enabled=False):
        t = tm.add_trigger(name, enabled=enabled, description=text, short_description=text,
                           display_as_objective=True, display_on_screen=True, mute_objectives=True)
        t.new_condition.player_defeated(source_player=GAIA)
        return t
    boards = [
        board("Objective 1", f"Measure the enemy wall.\nStand a man between the north-western flags.\nBricks counted: <BRICKS> of {BRICKS}\n"
              "Keep still while the patrol passes. Your food is running out.", enabled=True),
        board("Objective 2", f"Build the ladders.\nGather {LADDER_WOOD} wood before the food is gone."),
        board("Objective 3", "The storm has come.\nBring four militia to the flags at the foot of the north-eastern wall."),
        board("Objective 4", "Take both towers, then cross.\nKill the sentinels to open the outer wall.\n"
              f"Bring {MEN_NEEDED} soldiers to the flags on the hills. Go by the Thebes road!"),
        board("Aid from the town", "The town can help:\nSend 4 skirmishers to the flags at the south-western wall.\n"
              "Send a villager to the torches, to light false beacons.")]

    def show(trigger, old, new):
        trigger.new_effect.deactivate_trigger(trigger_id=boards[old].trigger_id)
        trigger.new_effect.activate_trigger(trigger_id=boards[new].trigger_id)

    # The game checks triggers from top to bottom once a second: clear, look, then count.
    begin = tm.add_trigger("Begin")
    put(begin, "PHASE", 1)
    begin.new_effect.patrol(source_player=BESIEGERS, object_list_unit_id=UnitInfo.SPEARMAN.ID, location_x=57, location_y=39, **PATROL_START)
    clear = tm.add_trigger("Clear", looping=True)
    put(clear, "WATCHER", 0); put(clear, "PATROL", 0)
    for name, player, area in (("WATCHER", PLATAEANS, COUNTING_PLACE), ("PATROL", BESIEGERS, PATROL_ABOVE)):
        look = tm.add_trigger(f"Look {name}", looping=True)
        look.new_condition.objects_in_area(quantity=1, source_player=player, **area)
        put(look, name, 1)
    call(tm.add_trigger("Tick", looping=True), "plataeaTick")

    counted = tm.add_trigger("Bricks counted")
    when(counted, "BRICKS", BRICKS, Comparison.LARGER_OR_EQUAL)
    put(counted, "PHASE", 2); show(counted, 0, 1)
    say(counted, "The count agrees. Now we know the height of their wall.")

    ladders = tm.add_trigger("Ladders built", enabled=False)
    ladders.new_condition.accumulate_attribute(quantity=LADDER_WOOD, attribute=Attribute.WOOD_STORAGE, source_player=PLATAEANS)
    call(ladders, "spendLadderWood")
    put(ladders, "PHASE", 3); show(ladders, 1, 2)
    ladders.new_effect.change_color_mood(quantity=5, color_mood=ColorMood.NIGHT)
    ladders.new_effect.change_diplomacy(diplomacy=DiplomacyState.ENEMY, source_player=PLATAEANS, target_player=BESIEGERS)
    say(ladders, "Wind, rain, and no moon. Tonight we go.")

    first = tm.add_trigger("Over the first wall", enabled=False)
    first.new_condition.objects_in_area(quantity=4, source_player=PLATAEANS, object_list=UnitInfo.MILITIA.ID, **FOOT_OF_WALL)
    first.new_effect.remove_object(source_player=BESIEGERS, selected_object_ids=made["inner"])
    put(first, "PHASE", 4); show(first, 2, 3)
    first.new_effect.activate_trigger(trigger_id=boards[4].trigger_id)
    say(first, "Ammias is on the wall! Six to each tower, and quietly.")

    towers = tm.add_trigger("Towers taken", enabled=False)
    for sentinel in made["sentinels"]: towers.new_condition.destroy_object(unit_object=sentinel)
    towers.new_effect.change_ownership(source_player=BESIEGERS, target_player=PLATAEANS, selected_object_ids=made["towers"])
    towers.new_effect.remove_object(source_player=BESIEGERS, selected_object_ids=made["outer"])
    put(towers, "ALARM", 1)
    say(towers, "Both towers are ours. Over the outer wall!")

    alarm = tm.add_trigger("Alarm")
    when(alarm, "ALARM", 1)
    alarm.new_effect.change_diplomacy(diplomacy=DiplomacyState.ENEMY, source_player=BESIEGERS, target_player=PLATAEANS)
    alarm.new_effect.ai_script_goal(ai_script_goal=1)
    say(alarm, "A tile has fallen. They have heard us!")

    sortie = tm.add_trigger("Sortie", enabled=False)
    sortie.new_condition.objects_in_area(quantity=4, source_player=PLATAEANS, object_list=UnitInfo.SKIRMISHER.ID, **FAR_SIDE)
    put(sortie, "SORTIE", 1)
    say(sortie, "The townsmen shout at the south-western wall. The enemy hesitates.")
    beacons = tm.add_trigger("False beacons", enabled=False)
    beacons.new_condition.objects_in_area(quantity=1, source_player=PLATAEANS, object_type=ObjectType.CIVILIAN, **SIGNAL_HILL)
    beacons.new_effect.create_object(object_list_unit_id=OtherInfo.TORCH_A.ID, source_player=GAIA, location_x=44, location_y=65)
    put(beacons, "BEACONS", 1)
    say(beacons, "Our fires burn beside theirs. Thebes cannot read the signal.")

    reserve = tm.add_trigger("The three hundred")
    when(reserve, "SEND_RESERVE", 1)
    reserve.new_effect.task_object(source_player=BESIEGERS, object_type=ObjectType.MILITARY, action_type=ActionType.ATTACK_MOVE, **AT_BREACH, **RESERVE_CAMP)
    say(reserve, "Torches in the south-east! The three hundred are coming.")
    thebans = tm.add_trigger("Thebans")
    when(thebans, "SEND_THEBANS", 1)
    for x in range(108, 116):
        thebans.new_effect.create_object(object_list_unit_id=UnitInfo.SCOUT_CAVALRY.ID, source_player=BESIEGERS, location_x=x, location_y=7)
    thebans.new_effect.task_object(source_player=BESIEGERS, object_type=ObjectType.MILITARY, action_type=ActionType.ATTACK_MOVE, **AT_BREACH, **THEBANS)
    say(thebans, "Horsemen from Thebes! They saw the fire signals.")

    win = tm.add_trigger("Escaped", enabled=False)
    win.new_condition.objects_in_area(quantity=MEN_NEEDED, source_player=PLATAEANS, object_type=ObjectType.MILITARY, **HILLS)
    say(win, "The hills at last. By morning we shall be on the road to Athens.")
    win.new_effect.declare_victory(source_player=PLATAEANS, enabled=1)
    for number, name, text in ((1, "Starved", "The food is gone. Plataea opens its gates."),
                               (2, "Too few", "Too few remain to make the attempt.")):
        lose = tm.add_trigger(name)
        when(lose, "LOST", number)
        say(lose, text)
        lose.new_effect.declare_victory(source_player=BESIEGERS, enabled=1)

    # The story unlocks one step at a time.
    for step, following in ((counted, [ladders]), (ladders, [first, sortie, beacons]), (first, [towers]), (towers, [win])):
        for t in following: step.new_effect.activate_trigger(trigger_id=t.trigger_id)


def write_story(scenario):
    m = scenario.message_manager
    m.instructions = ("Winter, 428 BC. The Peloponnesians have walled in Plataea, the food is failing, and no help comes from Athens. "
                      "Two walls, a ditch and a ring of towers stand between you and the hills.")
    m.hints = ("1. Watch the patrol before you count.\n2. Send four skirmishers to the south-western wall: the reserve will hesitate.\n"
               "3. Light the false beacons, or Thebes will send horsemen.\n4. They expect you on the Athens road. Take the other one.")
    m.history = "Thucydides says that 212 men reached Athens, and that the violence of the storm made it possible."


def main():
    settings.PRINT_STATUS_UPDATES = False
    scenario = AoE2DEScenario.from_default()
    scenario.xs_manager.xs_check.raise_on_error = True      # stop if the XS checker finds a fault
    set_up_players(scenario)
    draw_ground(scenario)
    made = place_objects(scenario)
    add_triggers(scenario, made)
    write_story(scenario)
    OUT.parent.mkdir(exist_ok=True)
    scenario.write_to_file(str(OUT))
    print("Built", OUT.name)


if __name__ == "__main__":
    main()

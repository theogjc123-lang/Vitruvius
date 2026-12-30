"""Build out/Circus Maximus.aoe2scenario.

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
from AoE2ScenarioParser.datasets.trigger_lists import (ActionType, Comparison, DiplomacyState, Operation,
                                                       VictoryCondition)
from AoE2ScenarioParser.datasets.units import UnitInfo
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "Circus Maximus.aoe2scenario"
GAIA, YOU = PlayerId.GAIA, PlayerId.ONE
CHARIOT = UnitInfo.WAR_CHARIOT_FOCUS_FIRE.ID       # number 1962; circus.xs has it too
FACTIONS = {1: "Blues", 2: "Reds", 3: "Greens", 4: "Whites"}

SIZE = 100
TRACK = (14, 34, 86, 66)                           # x1, y1, x2, y2: the sand
SPINA = (28, 48, 72, 51)                           # the long island in the middle
STALLS_X, GATE_X, LANES = 40, 43, {1: 36, 2: 39, 3: 42, 4: 45}

box = lambda x1, y1, x2, y2: dict(area_x1=x1, area_y1=y1, area_x2=x2, area_y2=y2)
# The four lines, in running order. Each is four tiles deep, so that nobody can leap over one between two seconds.
LINES = [box(50, 34, 53, 47), box(73, 48, 86, 51), box(50, 52, 53, 66), box(14, 48, 27, 51)]

# The betting yard, outside the wall: your clerk stands on a square before the gate opens.
SQUARES = {1: box(45, 74, 47, 76), 2: box(52, 74, 54, 76), 3: box(59, 74, 61, 76)}

# Name shown in the editor -> number. circus.xs uses the same numbers.
VARIABLES = {"NEXT_BLUE": 0, "NEXT_RED": 1, "NEXT_GREEN": 2, "NEXT_WHITE": 3,
             "LAP_BLUE": 4, "LAP_RED": 5, "LAP_GREEN": 6, "LAP_WHITE": 7,
             "PLACE": 8, "COUNTDOWN": 9, "GO": 10, "WINNER": 11,
             "RACE": 12, "STAKE": 13, "STAKED": 14, "RESET": 15, "SEASON": 16}


def aim(line, player):
    """Where a rival steers for each line. Every rival keeps a lane of its own, player 2 the innermost.
    The straight way from each point to the next passes clear of the spina."""
    out = (player - 2) * 2
    return [(52, 39 - out), (79 + out, 50), (51, 61 + out), (22 - out, 50)][line]


def set_up_players(scenario):
    manager = scenario.player_manager
    manager.active_players = 4
    # Nobody may win by conquest, or by having no enemies: only the triggers decide.
    scenario.option_manager.victory_condition = VictoryCondition.CUSTOM
    for number, faction in FACTIONS.items():
        player = manager.players[number]
        player.civilization = player.architecture_set = Civilization.ROMANS
        player.starting_age, player.lock_civ = StartingAge.CASTLE_AGE, True
        player.tribe_name, player.human = f"The {faction}", number == YOU
        player.food = player.wood = player.gold = player.stone = 0
        if number == YOU: player.gold = 100
        # Allies, so that no chariot is attacked by a stray click. Allies do not share the victory.
        player.allied_victory = False
        for other in FACTIONS:
            if other != number: player.set_player_diplomacy(other, DiplomacyState.ALLY)
        if number != YOU: player.set_custom_ai("Drivers", per_file_path=str(HERE / "Drivers.per"))
    manager.players[YOU].initial_player_view_x, manager.players[YOU].initial_player_view_y = 45, 41


def draw_circus(scenario):
    tiles, units = scenario.map_manager, scenario.unit_manager
    add = lambda player, thing, x, y: units.add_unit(player, thing, x + .5, y + .5)
    tiles.map_size = SIZE
    x1, y1, x2, y2 = TRACK
    sx1, sy1, sx2, sy2 = SPINA
    for x in range(SIZE):
        for y in range(SIZE):
            on_track, on_spina = x1 <= x <= x2 and y1 <= y <= y2, sx1 <= x <= sx2 and sy1 <= y <= sy2
            line = 50 <= x <= 53 and y1 <= y < sy1
            tiles.get_tile(x, y).terrain_id = (TerrainId.GRASS_1 if not on_track or on_spina
                                               else TerrainId.ROAD if line else TerrainId.DIRT_2)
    # A wall around the sand, and another around the spina.
    for a, b, c, d in ((x1 - 1, y1 - 1, x2 + 1, y2 + 1), SPINA):
        for x in range(a, c + 1):
            for y in range(b, d + 1):
                if x in (a, c) or y in (b, d): add(GAIA, BuildingInfo.STONE_WALL.ID, x, y)
    for x in range(32, 70, 6): add(GAIA, OtherInfo.TORCH_A.ID, x, 49)
    for y in range(y1, sy1): add(GAIA, BuildingInfo.PALISADE_WALL.ID, GATE_X, y)
    # One chariot each, and a stable outside. The stable matters: a player who owns nothing is defeated.
    for number, y in LANES.items():
        units.add_unit(number, CHARIOT, STALLS_X + .5, y + .5)
        units.add_unit(number, BuildingInfo.STABLE.ID, 20.5 + 14 * number, 26.5)
    # The clerk, and three squares marked by one, two and three torches.
    add(YOU, UnitInfo.VILLAGER_MALE.ID, 53, 79)
    for square, area in SQUARES.items():
        for x in range(area["area_x1"], area["area_x2"] + 1):
            for y in range(area["area_y1"], area["area_y2"] + 1): tiles.get_tile(x, y).terrain_id = TerrainId.ROAD
        for i in range(square): add(GAIA, OtherInfo.TORCH_A.ID, area["area_x1"] + i, area["area_y1"] - 1)


def add_triggers(scenario):
    tm = scenario.trigger_manager
    var = {name: tm.add_variable(name, number).variable_id for name, number in VARIABLES.items()}
    scenario.xs_manager.initialise_xs_trigger()
    scenario.xs_manager.add_script(xs_file_path=str(HERE / "circus.xs"))

    def put(trigger, name, value, operation=Operation.SET):
        trigger.new_effect.change_variable(quantity=value, operation=operation, variable=var[name])

    def when(trigger, name, value):
        trigger.new_condition.variable_value(quantity=value, variable=var[name], comparison=Comparison.EQUAL)

    def say(trigger, text):
        trigger.new_effect.send_chat(source_player=YOU, message=text)

    def drive(trigger, player, line):
        x, y = aim(line, player)
        trigger.new_effect.task_object(object_list_unit_id=CHARIOT, source_player=player, action_type=ActionType.MOVE,
                                       location_x=x, location_y=y)

    # This trigger never completes (Gaia cannot be defeated), so its text stays on screen.
    text = ("Race <RACE> of 3. End the season with 500 gold.\nThe gate opens in: <COUNTDOWN>    Gold on this race: <STAKED>\n"
            "Before the start, send your clerk to a square. One torch: 50 gold. Two: 100. Three: everything.\n"
            "Win and it comes back threefold. Second place returns it.\n"
            "Your lap: <LAP_BLUE>    Your place: <PLACE>\nReds: lap <LAP_RED>    Greens: lap <LAP_GREEN>    Whites: lap <LAP_WHITE>")
    board = tm.add_trigger("Orders", description=text, short_description=text,
                           display_as_objective=True, display_on_screen=True, mute_objectives=True)
    board.new_condition.player_defeated(source_player=GAIA)

    # The game checks triggers from top to bottom once a second. First the clerk, then the lines, for every driver.
    clear = tm.add_trigger("Clear the squares", looping=True)
    put(clear, "STAKE", 0)
    for square, area in SQUARES.items():
        look = tm.add_trigger(f"Clerk on square {square}", looping=True)
        look.new_condition.objects_in_area(quantity=1, object_list=UnitInfo.VILLAGER_MALE.ID, source_player=YOU, **area)
        put(look, "STAKE", square)
    colours = [name.split("_")[1] for name in VARIABLES if name.startswith("NEXT")]
    for player, colour in enumerate(colours, 1):
        for number, line in enumerate(LINES):
            cross = tm.add_trigger(f"{FACTIONS[player]} line {number}", looping=True)
            when(cross, f"NEXT_{colour}", number)
            cross.new_condition.objects_in_area(quantity=1, object_list=CHARIOT, source_player=player, **line)
            put(cross, f"NEXT_{colour}", (number + 1) % 4)
            if number == 0: put(cross, f"LAP_{colour}", 1, Operation.ADD)
            if player != YOU: drive(cross, player, (number + 1) % 4)

    # Then the script counts and judges.
    tick = tm.add_trigger("Tick", looping=True)
    tick.new_effect.script_call(message="void _circusTick() {\n    circusTick();\n}")

    # Then the triggers that answer it.
    go = tm.add_trigger("Open the gate", looping=True)
    when(go, "GO", 1); put(go, "GO", 0)
    go.new_effect.remove_object(object_list_unit_id=BuildingInfo.PALISADE_WALL.ID, source_player=GAIA,
                                **box(GATE_X, TRACK[1], GATE_X, SPINA[1] - 1))
    for player in list(FACTIONS)[1:]: drive(go, player, 0)
    say(go, "The cloth has fallen. They are off!")

    for player, faction in FACTIONS.items():
        won = tm.add_trigger(f"The {faction} win", looping=True)
        when(won, "WINNER", player); put(won, "WINNER", 0)
        say(won, "Victory for the Blues! Rome is shouting your name." if player == YOU else f"The {faction} have it. Go and rub down your horses.")

    # Between races: old chariots away, fresh ones in the stalls, and the gate shut again.
    reset = tm.add_trigger("Back to the stalls", looping=True)
    when(reset, "RESET", 1); put(reset, "RESET", 0)
    for player, y in LANES.items():
        reset.new_effect.remove_object(object_list_unit_id=CHARIOT, source_player=player)
        reset.new_effect.create_object(object_list_unit_id=CHARIOT, source_player=player, location_x=STALLS_X, location_y=y)
    for y in range(TRACK[1], SPINA[1]):
        reset.new_effect.create_object(object_list_unit_id=BuildingInfo.PALISADE_WALL.ID, source_player=GAIA, location_x=GATE_X, location_y=y)
    say(reset, "The sand is raked. Lay your wagers!")

    for number, winner, words in ((1, YOU, "You leave the Circus a rich man's envy."), (2, PlayerId.TWO, "The season is over, and your purse is thin.")):
        end = tm.add_trigger("Season won" if number == 1 else "Season lost")
        when(end, "SEASON", number)
        say(end, words)
        end.new_effect.declare_victory(source_player=winner, enabled=1)


def write_story(scenario):
    m = scenario.message_manager
    m.instructions = ("A day at the Circus Maximus. You drive for the Blues, against the Reds, the Greens and the Whites. "
                      "No blood today, only sand: three laps around the spina, and the first across the road wins. "
                      "The season has three races, and your purse holds 100 gold.")
    m.hints = ("1. Give several orders in advance: hold Shift and click around the turns.\n2. Stay close to the spina. The inner lane is the shortest.\n"
               "3. A line that you miss is not counted. Go back for it.\n4. Your rivals change their pace on every lap.\n"
               "5. Small wagers alone cannot reach 500 gold. At least once, you must be brave.")


def main():
    settings.PRINT_STATUS_UPDATES = False
    scenario = AoE2DEScenario.from_default()
    scenario.xs_manager.xs_check.raise_on_error = True      # stop if the XS checker finds a fault
    set_up_players(scenario)
    draw_circus(scenario)
    add_triggers(scenario)
    write_story(scenario)
    OUT.parent.mkdir(exist_ok=True)
    scenario.write_to_file(str(OUT))
    print("Built", OUT.name)


if __name__ == "__main__":
    main()

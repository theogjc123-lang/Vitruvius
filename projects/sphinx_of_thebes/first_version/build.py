"""Build out/The Sphinx of Thebes.aoe2scenario.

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
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, Operation, PanelLocation, VictoryCondition
from AoE2ScenarioParser.datasets.units import UnitInfo
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "The Sphinx of Thebes.aoe2scenario"
GAIA, YOU, SPHINX = PlayerId.GAIA, PlayerId.ONE, PlayerId.TWO
THINKER, FRIEND = UnitInfo.VILLAGER_MALE.ID, UnitInfo.MILITIA.ID

# The riddle, the three answers, and which of them is right.
RIDDLES = [
    ("What goes on four feet in the morning, two at noon, and three in the evening?", ("A lame horse", "Man", "The sun"), 2),
    ("Two sisters: each gives birth to the other. Who are they?", ("Day and night", "Rome and Carthage", "Bread and wine"), 1),
    ("My mother bore me, and soon I shall bear her. What am I?", ("An egg", "A river", "Ice"), 3),
    ("The more you take, the more you leave behind. What are they?", ("Debts", "Footsteps", "Taxes"), 2),
    ("I speak without a mouth, and know every language. What am I?", ("An echo", "A god", "A letter"), 1),
    ("I eat and I grow. Give me drink, and I die. What am I?", ("A wolf", "A miser", "Fire"), 3),
    ("It is yours alone, yet others use it more than you do. What is it?", ("Your purse", "Your name", "Your chair"), 2),
    ("I have cities without houses and rivers without water. What am I?", ("A dream", "An old man's story", "A map"), 3),
]

SIZE, MIDDLE = 40, 20
box = lambda x1, y1, x2, y2: dict(area_x1=x1, area_y1=y1, area_x2=x2, area_y2=y2)
SQUARES = {1: box(11, 22, 13, 24), 2: box(19, 22, 21, 24), 3: box(27, 22, 29, 24)}

# Name shown in the editor -> number. sphinx.xs uses the same numbers.
VARIABLES = {"ASK": 0, "SQUARE": 1, "CORRECT": 2, "RIDDLES": 3, "SECONDS": 4, "RIGHT": 5, "LIVES": 6, "VERDICT": 7, "ENDING": 8}


def set_up_players(scenario):
    manager = scenario.player_manager
    manager.active_players = 2
    scenario.option_manager.victory_condition = VictoryCondition.CUSTOM      # only the triggers decide
    for number, name in ((YOU, "Oedipus"), (SPHINX, "The Sphinx")):
        player = manager.players[number]
        player.civilization = player.architecture_set = Civilization.BYZANTINES
        player.starting_age, player.lock_civ = StartingAge.CASTLE_AGE, True
        player.tribe_name, player.human = name, number == YOU
        player.food = player.wood = player.gold = player.stone = 0
    manager.players[YOU].initial_player_view_x = manager.players[YOU].initial_player_view_y = MIDDLE


def draw_the_rock(scenario):
    tiles, units = scenario.map_manager, scenario.unit_manager
    tiles.map_size = SIZE
    for x in range(SIZE):
        for y in range(SIZE):
            edge = min(x, y, SIZE - 1 - x, SIZE - 1 - y)
            tiles.get_tile(x, y).terrain_id = TerrainId.FOREST_OAK if edge < 4 else TerrainId.DESERT_SAND
    # The game has no sphinx to offer, so she sits unseen in a small pyramid.
    units.add_unit(SPHINX, BuildingInfo.PYRAMID.ID, MIDDLE + .5, 12.5)
    for number, area in SQUARES.items():
        for x in range(area["area_x1"], area["area_x2"] + 1):
            for y in range(area["area_y1"], area["area_y2"] + 1): tiles.get_tile(x, y).terrain_id = TerrainId.ROAD
        # One, two or three torches tell the squares apart.
        for i in range(number): units.add_unit(GAIA, OtherInfo.TORCH_A.ID, area["area_x1"] + i + .5, area["area_y1"] - .5)
    units.add_unit(YOU, THINKER, MIDDLE + .5, 30.5)
    for x in (18, 22): units.add_unit(YOU, FRIEND, x + .5, 33.5)


def add_triggers(scenario):
    tm = scenario.trigger_manager
    var = {name: tm.add_variable(name, number).variable_id for name, number in VARIABLES.items()}
    scenario.xs_manager.initialise_xs_trigger()
    scenario.xs_manager.add_script(xs_file_path=str(HERE / "sphinx.xs"))

    def put(trigger, name, value):
        trigger.new_effect.change_variable(quantity=value, operation=Operation.SET, variable=var[name])

    def when(trigger, name, value):
        trigger.new_condition.variable_value(quantity=value, variable=var[name], comparison=Comparison.EQUAL)

    def say(trigger, text):
        trigger.new_effect.send_chat(source_player=YOU, message=text)

    # This trigger never completes (Gaia cannot be defeated), so its text stays on screen.
    text = ("Solve 5 riddles. Three mistakes, and the Sphinx has you.\nSeconds: <SECONDS>\nSolved: <RIGHT>    Mistakes left: <LIVES>\n"
            "Send your thinker to a square: one torch, two or three.")
    board = tm.add_trigger("Orders", description=text, short_description=text,
                           display_as_objective=True, display_on_screen=True, mute_objectives=True)
    board.new_condition.player_defeated(source_player=GAIA)

    # Checked from top to bottom once a second: first the facts, then the script, then the answers to it.
    count = tm.add_trigger("How many riddles")
    put(count, "RIDDLES", len(RIDDLES))
    clear = tm.add_trigger("Clear the squares", looping=True)
    put(clear, "SQUARE", 0)
    for number, area in SQUARES.items():
        look = tm.add_trigger(f"On square {number}", looping=True)
        look.new_condition.objects_in_area(quantity=1, object_list=THINKER, source_player=YOU, **area)
        put(look, "SQUARE", number)

    tick = tm.add_trigger("Tick", looping=True)
    tick.new_effect.script_call(message="void _sphinxTick() {\n    sphinxTick();\n}")

    # Each riddle is asked once at most, so its trigger does not loop.
    for number, (riddle, answers, right) in enumerate(RIDDLES, 1):
        ask = tm.add_trigger(f"Riddle {number}")
        when(ask, "ASK", number); put(ask, "CORRECT", right)
        words = "\n".join([riddle] + [f"{i}. {answer}" for i, answer in enumerate(answers, 1)])
        ask.new_effect.display_instructions(source_player=YOU, display_time=28, instruction_panel_position=PanelLocation.TOP, message=words)

    good = tm.add_trigger("Right", looping=True)
    when(good, "VERDICT", 1); put(good, "VERDICT", 0)
    say(good, "The Sphinx narrows her eyes. You are right.")
    bad = tm.add_trigger("Wrong", looping=True)
    when(bad, "VERDICT", 2); put(bad, "VERDICT", 0)
    say(bad, "Wrong. Something large moves in the dark.")
    bad.new_effect.remove_object(object_list_unit_id=FRIEND, source_player=YOU, max_units_affected=1, **box(0, 0, SIZE - 1, SIZE - 1))

    for number, winner, words in ((1, YOU, "She throws herself from her rock. Thebes is free!"), (2, SPHINX, "The Sphinx has dined. Thebes will send another.")):
        end = tm.add_trigger("Won" if number == 1 else "Lost")
        when(end, "ENDING", number)
        say(end, words)
        end.new_effect.declare_victory(source_player=winner, enabled=1)


def write_story(scenario):
    m = scenario.message_manager
    m.instructions = ("On the road to Thebes sits the Sphinx, and nobody passes who cannot answer her. You have your wits and two friends. "
                      "Listen to the riddle, and stand on the square of the right answer before the time is gone.")
    m.hints = "1. Only your thinker counts, not his friends.\n2. You may change your mind until the last second.\n3. If you stand nowhere, that is a mistake too."


def main():
    settings.PRINT_STATUS_UPDATES = False
    scenario = AoE2DEScenario.from_default()
    scenario.xs_manager.xs_check.raise_on_error = True      # stop if the XS checker finds a fault
    set_up_players(scenario)
    draw_the_rock(scenario)
    add_triggers(scenario)
    write_story(scenario)
    OUT.parent.mkdir(exist_ok=True)
    scenario.write_to_file(str(OUT))
    print("Built", OUT.name, "with", len(RIDDLES), "riddles")


if __name__ == "__main__":
    main()

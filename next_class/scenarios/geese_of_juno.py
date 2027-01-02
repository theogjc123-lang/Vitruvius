"""The Geese of Juno: Rome, 390 BC. Builds "The Geese of Juno.aoe2scenario" beside this file.

Setup:  pip install AoE2ScenarioParser==0.9.9
Run:    python geese_of_juno.py
"""
from pathlib import Path

from AoE2ScenarioParser import settings
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.terrains import TerrainId
from AoE2ScenarioParser.datasets.trigger_lists import (ActionType, Attribute, ColorMood, Comparison, DecisionOption,
                                                       DiplomacyState, ObjectType, Operation, PanelLocation, VictoryCondition)
from AoE2ScenarioParser.datasets.units import UnitInfo
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

ROMANS, GAULS = PlayerId.ONE, PlayerId.TWO
HILL = dict(area_x1=28, area_y1=28, area_x2=51, area_y2=51)     # the Capitol, walled, in the middle of 80 x 80 tiles
CLIFF = dict(area_x1=29, area_y1=36, area_x2=34, area_y2=43)    # inside the west wall, where the Gauls come up
WAVES = [(6, 30), (8, 60), (12, 120)]                           # Gauls, and seconds after the alarm
QUIET = 75                                                      # seconds before the first hand reaches the top
NO, YES = 1, 2                                                  # what the variable EATEN may be; 0 is "not answered"


def draw_map(scenario):
    tiles, units = scenario.map_manager, scenario.unit_manager
    tiles.map_color_mood = ColorMood.NIGHT
    x1, y1, x2, y2 = HILL.values()
    for tile in tiles.get_square_1d(x1, y1, x2, y2):
        tile.terrain_id = TerrainId.GRASS_DRY
    for i in range(x1, x2 + 1):
        for x, y in {(i, y1), (i, y2), (x1, i), (x2, i)}:
            units.add_unit(ROMANS, BuildingInfo.STONE_WALL.ID, x + .5, y + .5)
    scene = {"manlius": units.add_unit(ROMANS, UnitInfo.CENTURION.ID, 44.5, 40.5),
             "temple": units.add_unit(ROMANS, BuildingInfo.MONASTERY.ID, 41.5, 35.5)}
    for i in range(10):
        units.add_unit(ROMANS, UnitInfo.LEGIONARY.ID, 45.5 + i % 2, 37.5 + i // 2)
    for i in range(6):
        units.add_unit(PlayerId.GAIA, UnitInfo.GOOSE.ID, 37.5 + i % 3, 39.5 + i // 3)
    for y in (34.5, 45.5):
        units.add_unit(PlayerId.GAIA, OtherInfo.TORCH_A.ID, 36.5, y)
    for i in range(8):
        units.add_unit(GAULS, BuildingInfo.HUT_A.ID, 8.5 + 3 * (i % 2), 28.5 + 3 * i)
    return scene


def set_up_players(scenario):
    romans, gauls = scenario.player_manager.players[ROMANS], scenario.player_manager.players[GAULS]
    romans.civilization, gauls.civilization = Civilization.ROMANS, Civilization.CELTS
    for player in (romans, gauls):
        player.starting_age, player.lock_civ = StartingAge.CASTLE_AGE, True
        player.food = player.wood = player.gold = player.stone = 0
    romans.human, gauls.human = True, False
    gauls.set_immobile_ai()                                     # the triggers command them, not an AI
    scenario.option_manager.victory_condition = VictoryCondition.CUSTOM      # and only the triggers decide who wins
    romans.initial_camera_x, romans.initial_camera_y = 42, 40
    romans.set_player_diplomacy(GAULS, DiplomacyState.ENEMY)
    gauls.set_player_diplomacy(ROMANS, DiplomacyState.ENEMY)


def add_triggers(scenario, scene):
    tm = scenario.trigger_manager
    eaten = tm.add_variable("EATEN").variable_id
    climbed = tm.add_variable("CLIMBED").variable_id
    manlius, temple = scene["manlius"].reference_id, scene["temple"].reference_id

    def objective(name, text, **more):
        return tm.add_trigger(name, description=text, short_description=text, display_as_objective=True,
                              display_on_screen=True, **more)

    def speak(trigger, who, text, seconds=12):
        trigger.new_effect.display_instructions(object_list_unit_id=who, source_player=ROMANS, display_time=seconds,
                                                instruction_panel_position=PanelLocation.TOP, play_sound=True, message=text)

    # The night begins with hunger, and a question.
    start = tm.add_trigger("Night")
    start.new_effect.change_object_name(source_player=ROMANS, selected_object_ids=manlius, message="Marcus Manlius")
    start.new_effect.change_object_name(source_player=ROMANS, selected_object_ids=temple, message="Temple of Juno")
    speak(start, UnitInfo.CENTURION.ID, "The city is lost. Only the Capitol still stands, and the granary is empty.")
    ask = tm.add_trigger("The question")
    ask.new_condition.timer(timer=14)
    ask.new_effect.create_decision(decision_id=1, message="The men are starving. The geese are sacred to Juno. Shall we eat them?",
                                   message_option1="No. They belong to the goddess.", message_option2="Yes. Juno will forgive us.")
    spare = tm.add_trigger("Spared")
    spare.new_condition.decision_triggered(decision_id=1, decision_option=DecisionOption.Option1)
    spare.new_effect.change_variable(variable=eaten, operation=Operation.SET, quantity=NO)
    speak(spare, UnitInfo.GOOSE.ID, "The geese walk on, unaware of the debate.")
    eat = tm.add_trigger("Eaten")
    eat.new_condition.decision_triggered(decision_id=1, decision_option=DecisionOption.Option2)
    eat.new_effect.change_variable(variable=eaten, operation=Operation.SET, quantity=YES)
    eat.new_effect.remove_object(object_list_unit_id=UnitInfo.GOOSE.ID, source_player=PlayerId.GAIA)
    eat.new_effect.modify_resource(source_player=ROMANS, tribute_list=Attribute.FOOD_STORAGE, operation=Operation.ADD, quantity=300)
    for x in range(4):
        eat.new_effect.create_object(object_list_unit_id=UnitInfo.LEGIONARY.ID, source_player=ROMANS, location_x=46 + x, location_y=45)
    speak(eat, UnitInfo.LEGIONARY.ID, "Four sick men can stand again. It is very quiet tonight.")

    # Only the geese give a warning. Without them nothing tells the player that the Gauls are coming.
    warn = tm.add_trigger("The geese cry")
    warn.new_condition.timer(timer=QUIET)
    warn.new_condition.variable_value(variable=eaten, comparison=Comparison.LESS, quantity=YES)
    speak(warn, UnitInfo.GOOSE.ID, "The geese! They scream and beat their wings. Somebody is at the western wall!")
    warn.new_effect.change_view(source_player=ROMANS, location_x=33, location_y=40, scroll=True, quantity=2)

    # The waves climb in any case. Each comes up on tiles of its own and runs for the temple.
    for number, (gauls, later) in enumerate(WAVES, 1):
        wave = tm.add_trigger(f"Wave {number}")
        wave.new_condition.timer(timer=QUIET + later)
        for i in range(gauls):
            wave.new_effect.create_object(object_list_unit_id=UnitInfo.WOAD_RAIDER.ID, source_player=GAULS,
                                          location_x=30 + i % 3, location_y=37 + i // 3)
        wave.new_effect.task_object(source_player=GAULS, object_type=ObjectType.MILITARY, location_x=40, location_y=38,
                                    action_type=ActionType.ATTACK_MOVE, **CLIFF)
        wave.new_effect.change_variable(variable=climbed, operation=Operation.ADD, quantity=1)

    # The end. Counting the waves first: before the Gauls come there are also no Gauls.
    hold = objective("Hold the Capitol", "Throw the Gauls back from the Capitol.")
    hold.new_condition.variable_value(variable=climbed, comparison=Comparison.EQUAL, quantity=len(WAVES))
    hold.new_condition.own_fewer_objects(source_player=GAULS, object_type=ObjectType.MILITARY, quantity=0)
    hold.new_effect.store_key_value(variable=eaten, message="geese")          # the next scenario of the campaign asks for it
    hold.new_effect.declare_victory(source_player=ROMANS, enabled=True)
    for name, text, lost in (("Manlius lives", "Marcus Manlius must live.", manlius), ("The temple", "The Temple of Juno must not fall.", temple)):
        rule = objective(name, text)
        rule.new_condition.destroy_object(unit_object=lost)
        rule.new_effect.declare_victory(source_player=ROMANS, enabled=False)


def main(folder=Path(__file__).resolve().parent):
    settings.PRINT_STATUS_UPDATES = False
    scenario = AoE2DEScenario.from_default()
    set_up_players(scenario)
    scene = draw_map(scenario)
    add_triggers(scenario, scene)
    text = scenario.message_manager
    text.instructions = "Rome, 390 BC. The Gauls hold the city. A few hundred Romans hold the Capitol."
    text.hints = "Listen to the geese. Keep Manlius near the western wall, but not in front of it."
    text.victory = "The hill is saved, and dawn finds the Gauls at its foot. Rome will remember who was awake."
    text.loss = "The Capitol has fallen, and nobody heard it happen."
    scenario.write_to_file(str(Path(folder) / "The Geese of Juno.aoe2scenario"))
    return scenario


if __name__ == "__main__":
    main()

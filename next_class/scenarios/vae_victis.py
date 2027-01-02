"""Vae Victis: the second scenario, after The Geese of Juno. Builds "Vae Victis.aoe2scenario" beside this file.

Setup:  pip install AoE2ScenarioParser==0.9.9
Run:    python vae_victis.py
"""
from pathlib import Path

from AoE2ScenarioParser import settings
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import (Attribute, Comparison, DecisionOption, DiplomacyState, ObjectType,
                                                       Operation, PanelLocation, TimeUnit, VictoryCondition)
from AoE2ScenarioParser.datasets.units import UnitInfo
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

ROMANS, GAULS = PlayerId.ONE, PlayerId.TWO
RANSOM, DEMAND = 1000, 300          # gold: what was agreed, and what Brennus adds when he throws in his sword
WAIT = 240                          # seconds until Camillus arrives
SPARED, EATEN = 1, 2                # what the first scenario may have written under "geese"; 0 if nobody answered


def set_up_players(scenario):
    romans, gauls = scenario.player_manager.players[ROMANS], scenario.player_manager.players[GAULS]
    romans.civilization, gauls.civilization = Civilization.ROMANS, Civilization.CELTS
    for player in (romans, gauls):
        player.starting_age, player.lock_civ = StartingAge.CASTLE_AGE, True
    romans.food, romans.wood, romans.gold, romans.stone = 400, 400, RANSOM, 200
    romans.human, gauls.human = True, False
    gauls.set_immobile_ai()                                         # the triggers command them, not an AI
    scenario.option_manager.victory_condition = VictoryCondition.CUSTOM     # and only the triggers decide who wins
    romans.initial_camera_x, romans.initial_camera_y = 22, 40
    romans.set_player_diplomacy(GAULS, DiplomacyState.NEUTRAL)      # a truce, while the gold is weighed
    gauls.set_player_diplomacy(ROMANS, DiplomacyState.NEUTRAL)


def draw_map(scenario):
    units = scenario.unit_manager
    units.add_unit(ROMANS, BuildingInfo.TOWN_CENTER.ID, 18, 40)
    units.add_unit(ROMANS, BuildingInfo.BARRACKS.ID, 18.5, 31.5)
    for i in range(5):                                              # gold, food and wood, or the second payment could never be made
        units.add_unit(PlayerId.GAIA, OtherInfo.GOLD_MINE.ID, 12.5 + i % 3, 50.5 + i // 3)
        units.add_unit(PlayerId.GAIA, OtherInfo.FORAGE_BUSH.ID, 24.5 + i % 3, 30.5 + i // 3)
    for i in range(40):
        units.add_unit(PlayerId.GAIA, OtherInfo.TREE_OAK.ID, 3.5 + i % 4, 35.5 + i // 4)
    for i in range(8):
        units.add_unit(ROMANS, UnitInfo.VILLAGER_MALE.ID, 22.5, 36.5 + i)
    for i in range(12):
        units.add_unit(ROMANS, UnitInfo.LEGIONARY.ID, 26.5 + i // 6, 37.5 + i % 6)
    for i in range(24):
        units.add_unit(GAULS, UnitInfo.WOAD_RAIDER.ID, 50.5 + i // 8, 36.5 + i % 8)
    return units.add_unit(GAULS, UnitInfo.KNIGHT.ID, 48.5, 40.5)


def add_triggers(scenario, brennus):
    tm = scenario.trigger_manager
    geese = tm.add_variable("GEESE").variable_id
    chief = brennus.reference_id

    def speak(trigger, who, player, text):
        trigger.new_effect.display_instructions(object_list_unit_id=who, source_player=player, display_time=12, play_sound=True,
                                                instruction_panel_position=PanelLocation.TOP, message=text)

    def war(trigger):
        for a, b in ((ROMANS, GAULS), (GAULS, ROMANS)):
            trigger.new_effect.change_diplomacy(source_player=a, target_player=b, diplomacy=DiplomacyState.ENEMY)
        trigger.new_effect.attack_move(source_player=GAULS, object_type=ObjectType.MILITARY, location_x=20, location_y=40)

    # What happened in the first scenario. Played alone, there is no such key, and the default says that the geese live.
    memory = tm.add_trigger("Memory")
    memory.new_effect.load_key_value(variable=geese, message="geese", quantity=SPARED)
    memory.new_effect.change_object_name(source_player=GAULS, selected_object_ids=chief, message="Brennus")
    speak(memory, UnitInfo.KNIGHT.ID, GAULS, f"We agreed on {RANSOM} pounds of gold. Put it on the scales.")

    weigh = tm.add_trigger("The scales")
    weigh.new_condition.timer(timer=15)
    weigh.new_effect.tribute(source_player=ROMANS, target_player=GAULS, tribute_list=Attribute.GOLD_STORAGE, quantity=RANSOM)
    weigh.new_effect.create_decision(decision_id=1, message=f"The weights are false, and Brennus throws his sword upon them. {DEMAND} more!",
                                     message_option1="Pay. We need time.", message_option2="Not one coin more.")

    # Paying buys time. Camillus finds the gold, or he finds the battle.
    pay = tm.add_trigger("Vae victis")
    pay.new_condition.decision_triggered(decision_id=1, decision_option=DecisionOption.Option1)
    speak(pay, UnitInfo.KNIGHT.ID, GAULS, f"Vae victis! Woe to the conquered. Bring me {DEMAND} more, and be quick.")
    refuse = tm.add_trigger("Refusal")
    refuse.new_condition.decision_triggered(decision_id=1, decision_option=DecisionOption.Option2)
    speak(refuse, UnitInfo.LEGIONARY.ID, ROMANS, "Then weigh this, Brennus!")
    war(refuse)

    collect = tm.add_trigger("The rest", enabled=False, description=f"Gather {DEMAND} gold for Brennus.", short_description=f"Gather {DEMAND} gold.",
                             display_as_objective=True, display_on_screen=True)
    collect.new_condition.accumulate_attribute(source_player=ROMANS, attribute=Attribute.GOLD_STORAGE, quantity=DEMAND)
    collect.new_effect.tribute(source_player=ROMANS, target_player=GAULS, tribute_list=Attribute.GOLD_STORAGE, quantity=DEMAND)
    speak(collect, UnitInfo.KNIGHT.ID, GAULS, "You see? One learns to count.")
    pay.new_effect.activate_trigger(trigger_id=collect.trigger_id)
    pay.new_effect.modify_resource(source_player=ROMANS, tribute_list=Attribute.GOLD_STORAGE, operation=Operation.ADD, quantity=DEMAND // 2)

    clock = tm.add_trigger("The clock")
    clock.new_effect.display_timer(timer=1, display_time=WAIT, time_unit=TimeUnit.SECONDS, reset_timer=True, message="Camillus is near: <TIMER>")
    arrive = tm.add_trigger("Camillus")
    arrive.new_condition.timer(timer=WAIT)
    arrive.new_effect.clear_timer(timer=1)
    for i in range(10):
        arrive.new_effect.create_object(object_list_unit_id=UnitInfo.LEGIONARY.ID, source_player=ROMANS, location_x=36 + i % 5, location_y=8 + i // 5)
    speak(arrive, UnitInfo.CENTURION.ID, ROMANS, "Take away that gold. Rome is bought back with iron!")
    war(arrive)
    thanks = tm.add_trigger("Juno remembers")
    thanks.new_condition.timer(timer=WAIT + 1)
    thanks.new_condition.variable_value(variable=geese, comparison=Comparison.LESS, quantity=EATEN)
    for i in range(6):
        thanks.new_effect.create_object(object_list_unit_id=UnitInfo.CENTURION.ID, source_player=ROMANS, location_x=36 + i, location_y=11)
    thanks.new_effect.send_chat(source_player=ROMANS, message="The men who watched with the geese have come down to fight beside you.")

    win = tm.add_trigger("Brennus falls", description="Kill Brennus.", short_description="Kill Brennus.", display_as_objective=True, display_on_screen=True)
    win.new_condition.destroy_object(unit_object=chief)
    win.new_effect.declare_victory(source_player=ROMANS, enabled=True)
    lose = tm.add_trigger("The city is lost")
    lose.new_condition.own_fewer_objects(source_player=ROMANS, object_list=BuildingInfo.TOWN_CENTER.ID, quantity=0)
    lose.new_effect.declare_victory(source_player=ROMANS, enabled=False)


def main(folder=Path(__file__).resolve().parent):
    settings.PRINT_STATUS_UPDATES = False
    scenario = AoE2DEScenario.from_default()
    set_up_players(scenario)
    add_triggers(scenario, draw_map(scenario))
    text = scenario.message_manager
    text.instructions = "Rome has agreed to buy her freedom. The gold lies ready, and Brennus has brought the scales."
    text.victory = "Brennus is dead, and the scales lie broken in the grass. Camillus is called the second founder of Rome."
    text.loss = "Vae victis."
    scenario.write_to_file(str(Path(folder) / "Vae Victis.aoe2scenario"))
    return scenario


if __name__ == "__main__":
    main()

"""Rebuild the opening map of a recorded game as a scenario you can edit.
Usage: python replay_to_scenario.py game.aoe2record "My Map.aoe2scenario"
Needs: pip install mgz AoE2ScenarioParser==0.9.9
Copies the ground, the heights and the starting objects. It does not copy the play.
"""
import sys
from mgz.model import parse_match
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario


def convert(source, target):
    with open(source, "rb") as f:
        match = parse_match(f)
    scenario = AoE2DEScenario.from_default()
    ground = scenario.map_manager
    ground.map_size = match.map.dimension
    for tile in match.map.tiles:
        here = ground.get_tile(tile.position.x, tile.position.y)
        here.terrain_id, here.elevation = tile.terrain, tile.elevation
    scenario.player_manager.active_players = len(match.players)
    groups = [(0, match.gaia)] + [(p.number, p.objects) for p in match.players]
    placed = 0
    for player, things in groups:
        for thing in things:
            place = thing.position
            if place and 0 <= place.x < match.map.dimension and 0 <= place.y < match.map.dimension:
                scenario.unit_manager.add_unit(player, thing.object_id, place.x, place.y)
                placed += 1
    scenario.write_to_file(str(target))
    return placed


if __name__ == "__main__":
    print(convert(sys.argv[1], sys.argv[2]), "objects placed")

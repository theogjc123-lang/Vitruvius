"""Turn a small painting into the ground of a scenario. One pixel becomes one tile.
Usage: python picture_to_scenario.py painting.png "My Map.aoe2scenario"
Needs: pip install pillow AoE2ScenarioParser==0.9.9
Paint a square picture, up to 240 pixels wide. Each pixel takes the nearest colour below.
"""
import sys
from PIL import Image
from AoE2ScenarioParser.datasets.terrains import TerrainId
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

COLOURS = {(0, 160, 0): TerrainId.GRASS_1, (0, 0, 255): TerrainId.WATER_SHALLOW, (255, 220, 120): TerrainId.BEACH,
           (140, 90, 40): TerrainId.DIRT_1, (255, 255, 255): TerrainId.SNOW}


def nearest(pixel):
    return COLOURS[min(COLOURS, key=lambda c: sum((a - b) ** 2 for a, b in zip(c, pixel)))]


def convert(source, target):
    picture = Image.open(source).convert("RGB")
    if picture.width != picture.height or picture.width > 240:
        raise SystemExit("The picture must be square and at most 240 pixels wide.")
    scenario = AoE2DEScenario.from_default()
    ground = scenario.map_manager
    ground.map_size = size = picture.width
    # The picture's top left corner becomes tile 0, 0: the left corner of the diamond in the game.
    for x in range(size):
        for y in range(size):
            ground.get_tile(x, y).terrain_id = nearest(picture.getpixel((x, y)))
    scenario.write_to_file(str(target))
    return size


if __name__ == "__main__":
    print("Map size:", convert(sys.argv[1], sys.argv[2]))

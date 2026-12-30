# Converters

Small Python programs that turn one kind of file into another. Each has been run on a real file and is tested by `tests/test_converters.py`. The scenarios they make have not been opened in the game.

| Program | From | To |
|---|---|---|
| `scenario_to_text.py` | `.aoe2scenario` | readable triggers, the XS and each AI |
| `replay_to_csv.py` | `.aoe2record` | a spreadsheet of building, research and unit orders |
| `replay_to_scenario.py` | `.aoe2record` | an editable `.aoe2scenario` of the opening map |
| `picture_to_scenario.py` | `.png` | the ground of an `.aoe2scenario` |
| `table_to_xs.py` | `.csv` | an XS function that changes units |

Setup: `pip install AoE2ScenarioParser==0.9.9 mgz pillow`

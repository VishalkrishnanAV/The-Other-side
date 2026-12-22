# The Other Side: prison ground floor, version 2 (after the 22 December QA report)

**First:** extract `Prison_GroundFloor_Part1.zip`, `Prison_GroundFloor_Part2.zip` and `Prison_GroundFloor_Assets.zip` into the same new folder and let them merge. Do not extract over version 1. Part 2 holds the normal and height maps, and the scene needs them.

Then open `Prison_GroundFloor/Prison_GroundFloor.blend` in Blender 5.1 or newer. Keep the `textures` folder beside it.

`QA_RESPONSE.md` lists every point in the QA report and what was done about it.

## What is in each folder
- `Prison_GroundFloor/Prison_GroundFloor.blend`: the whole floor, lit, with 40 cameras.
- `Prison_GroundFloor/Prison_AssetLibrary.blend`: 670 reusable models laid out in rows and marked as assets.
- `Prison_GroundFloor/textures/`: the maps the scene uses. Most now come from the TOS packs, enlarged to 2048 px with fine detail added.
- `Prison_GroundFloor_Assets/`: 835 FBX files in `Props`, `Structure` and `Signs_Decals`.
  - `asset_list.csv`: size, triangles and use count.
  - `material_textures.csv`: which textures belong to each material.
  - `material_overrides.csv`: objects that wear a different material in the scene than on the FBX, such as the wing colours on shared cell shells.

## Story states (collection 08_STORY_STATES)
Each group holds alternatives. Show one per group and hide the others with both the eye and camera icons. The file opens in the arrival state.

| Group | States |
|---|---|
| A107_Wall | 01_Bare (default), 02_KeyDrawing_Early, 03_KeyDrawing_Finished |
| A107_Food | 01_Arrival_EmptyBowl (default), 02_FirstMeal_Spilled, 03_FirstMeal_Dried |
| A107_Bedding | 01_Made (default), 02_AfterInjury_Disturbed |
| GateA | 01_Closed (default), 02_Escort_NorthLeafOpen, 03_Alarm_BothLeavesAjar |
| GuardRoom | 01_CardGame (default), 02_AlarmHeard_HandsDown, 03_Abandoned |
| Visiting | 01_FirstVisit_TableClear (default), 02_SecondVisit_WrappedDish, 03_AfterVisit_EmptyPlace |
| Yard | 01_Undisturbed (default), 02_Digging, 03_Filled |
| Block_A | 01_Arrival_UnclaimedMat (default on, hide after arrival) |

The three A107 groups are separate on purpose, so a change can persist into the next chapter without resetting the others.

## Test poses and actions
- `09_BLOCKING_TESTS` (hidden) has simple stand-in figures for the handshake, card game and digging.
- Six short actions named `TEST_...` are saved in the file but not assigned: A107 latch, flap, bolt and door, the Gate A leaf, and the playable card. Pick them in the Action editor on the matching object. They are motion tests, not finished animation.

## Conventions
- Metres, Z up, +Y is north. The centre of Post 01 is (0, 0, 0).
- Normal maps are OpenGL (+Y). The TOS packs are DirectX, so their green channel was flipped.
- Height maps are 16-bit at half the size of the other maps.
- FBX files carry geometry, UVs and material names, not texture links.
- Cell doors are `Cell_001_Door_LOCKED` to `Cell_200_Door_LOCKED`. The flap, latch, bolt and number are children of the door. Cell A-107 is `Cell_107`.

## Collections
01 cell wings, 02 hub and Block A, 03 east building, 04 grounds, 05 roofs and ceilings (hide it to see the plan from above), 06 lights, 07 cameras, 08 story states, 09 blocking tests.

## Remove when the second floor is built
`SM_East_RoofSlab_until_floor2`, `SM_TEMP_S1_ShaftCap_until_floor2`, `SM_TEMP_S2_ShaftCap_until_floor2`.

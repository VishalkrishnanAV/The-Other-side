# The Other Side: prison ground floor, version 3 (rebuilt from the visual atlas)

**First:** extract all the `Prison_GroundFloor_*.zip` files into the same new folder and let them merge. Do not extract over version 1 or 2.

Then open `Prison_GroundFloor/Prison_GroundFloor.blend` in Blender 5.1 or newer. Keep the `textures` folder beside it. The file is heavy (about 23 million triangles before repeats), so hide the collections you are not working on.

## What is in each folder
- `Prison_GroundFloor/Prison_GroundFloor.blend`: everything. The scene `Prison ground floor` is the joined floor (atlas views 1 to 64). Views 65 to 84 (service buildings and grounds) are separate scenes named after their view, such as `V65 Workshop`.
- `Prison_GroundFloor/textures/`: the image maps the scene uses.
- `Prison_GroundFloor_Assets/Props` and `Structure`: every distinct model as its own FBX. `asset_list.csv` gives size, triangles, use count and materials.
- `Prison_GroundFloor_Assets/Textures`: baked PBR maps, `T_<material>_BaseColor`, `_Roughness`, `_Normal` and, where needed, `_Metallic` and `_Opacity`, at 1024 px. `material_list.csv` says which ones tile and how many metres one tile covers.
- `Atlas_Checklist.xlsx`: every asset and texture in the 84 pictures, with its state.
- `side_by_side/`: atlas picture above, render below, one image per view.

On GitHub the same scenes are split into several .blend files, because GitHub refuses files over 100 MB.

## Cameras
There is one camera per atlas view, named `V01_...` to `V84_...`.

## Collections in the joined floor
01 cell arms, 02 hub, 03 east rooms, 04 halls and links, 05 doorways, 06 roofs and ground (hide it to look in from above), 07 cells, 08 story states.

## Story states (collection 08_STORY_STATES)
Each group holds alternatives. Show one per group and hide the others with both the eye and camera icons.

## Conventions
- Metres, Z up. The hub centre is (0, 0, 0).
- Normal maps are OpenGL (+Y).
- FBX files carry geometry, UVs and material names, not texture links.
- `M_Smoke` (chimney smoke) is a volume effect, so it has no baked maps.
- Cell doors are `Cell_001_Door_LOCKED` to `Cell_200_Door_LOCKED`. The flap, latch, bolt and number are children of the door.
- Damage, wear and grime on walls and props are procedural in Blender. The baked maps repeat, so they do not carry the exact placement of every stain.

## Known differences from the atlas
- Five cell arms, where picture 84 shows four, because the 200 cells need five.
- Corridors in the arms keep the 2.7 m width and the fork angle of the plan. At the angle in the pictures, the cells would overlap.
- Door 107 stands near the start of its corridor, as in picture 41, so 107 and 101 swapped places.
- Rooms resized to the pictures make the east building about 80 m long, with closed gaps between some rooms.
- `Atlas_Checklist.xlsx` lists the remaining differences item by item.

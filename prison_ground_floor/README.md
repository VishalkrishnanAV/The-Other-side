# The Other Side: prison ground floor (atlas sheets 01, 02 and 05)

Open `Prison_GroundFloor/Prison_GroundFloor.blend` in Blender 5.1 or newer. Keep the `textures` folder beside it.

## What is in each folder
- `Prison_GroundFloor/Prison_GroundFloor.blend`: the whole floor, lit, with 25 cameras.
- `Prison_GroundFloor/Prison_AssetLibrary.blend`: every reusable model laid out in rows and marked as an asset.
- `Prison_GroundFloor/textures/`: 43 material sets (base color, normal, roughness, AO, height, and wetness or metallic where the material needs it) plus sign and decal atlases.
- `Prison_GroundFloor_Assets/`: one FBX per model in `Props`, `Structure` and `Signs_Decals`. `asset_list.csv` gives size, triangles and use count. `material_textures.csv` says which textures belong to each material.
- `renders/`: preview images.

## Conventions
- Metres, Z up, +Y is north. The centre of Post 01 is (0, 0, 0).
- Normal maps are OpenGL (+Y). For DirectX, flip the green channel.
- Height maps are 16-bit at half the size of the other maps.
- FBX files carry geometry, UVs and material names, not texture links. Use `material_textures.csv`.
- Cell doors are named `Cell_001_Door_LOCKED` to `Cell_200_Door_LOCKED`. Cell A-107 is `Cell_107`.
- Cell ceilings and gallery ceilings are 2.9 m; hub and east building ceilings are 3.6 m.

## Collections
01 cell wings, 02 hub and Block A, 03 east building, 04 grounds, 05 roofs and ceilings (hide it to see the plan from above), 06 lights, 07 cameras.

## Remove when the second floor is built
`SM_East_RoofSlab_until_floor2`, `SM_TEMP_S1_ShaftCap_until_floor2`, `SM_TEMP_S2_ShaftCap_until_floor2`.

# Response to the visual QA report (ground floor)

## Critical
| Finding | What changed |
|---|---|
| Repeated exposed-brick patches | All repeated holes are gone. Exposed brick now appears once, on A107's window wall, as modelled geometry with level courses. The finished walls use the pack's plaster and paint with a different starting point per object. |
| Looks abandoned | Walls, doors, floors and ceilings rebuilt from packs A to H. Rust is limited to small chips on 199 cell doors; only A107 keeps a heavily rusted door. Wear marks sit where something causes them. |
| Food hatch is one piece | Every cell door has a real 340 x 150 mm opening, with separate flap, latch and bolt objects that pivot at the right place. The meal bowl passes with 135 mm spare in width and 90 mm in height. |
| Visiting grille blocks the handshake | The north-west table is a contact station. Its screen stops short and leaves 1.17 m open. In the stand-in pose the two palms are 17 mm apart. The other three tables keep full screens. |
| A107 key drawing already there | The wall is bare on arrival. The early drawing, and the finished drawing with its charcoal smear, are separate states. |
| Cards, cups and bottle are one mesh | Deck, scatter, single playable card, hands, cups, bottle, ashtray and mug are all separate objects. |

## High priority
| Finding | What changed |
|---|---|
| Repeated cell furniture | All 200 cells follow `Block_A_200.csv` for bedding, bowl and cup, marks, wall panels and lamps. Lamp flags were changed only where two neighbours would both be dark. |
| Similar admin and sanitation rooms | All 26 rooms and the round hall were redressed around one task each, using the `East_27.csv` palettes and anchors, with a few swaps noted below. |
| Regular snow and icicles | Icicles hang in groups under runoff points, drifts gather on the sheltered sides, doorways are shovelled and have thrown-up banks. |
| No grave-digging area | A marked site near (67.5, 45) has three ground states, a tool rest, two shovels, a pickaxe, a spoil pile and a snow verge. |

## Other points
- **Galleries:** each of the ten has its own landmark, and each arm has its own paint pair.
- **Card table:** smaller (1.55 x 0.92 m). The three seated stand-ins are 0.61 to 0.81 m from the playable card, measured from the shoulder.
- **Post 01:** the 31 mm gap under the desks is closed. Two desks now face Gate A.
- **Wall furniture:** props on the outer walls of the east building stood 100 mm off the wall. They now touch it.
- **Interrogation:** visible lamp cable, a faint return on the back wall and a thin light for the guard.
- **Round hall and central hall:** the star is muted, a dry worn path crosses it, and the far end of the hall is lit.
- **Courts:** two wide wheel paths and a turn where the truck stops.
- **Utilities:** boiler end pinching fixed, dark flue added, generator stain, refuse store lit.
- **Horizon:** hills and tree belts beyond the walls.
- **Workshop and transfer:** new cameras just inside each door.
- **Weight:** 24 million triangles in the scene, down from 68 million.

## Where this differs from the schedule
- The laundry uses painted block and the D08 floor. The search, admission, reception and parcel rooms use the nearest matching pair rather than the exact one listed, so neighbouring rooms stay distinct.
- W23 was left out of the exam room because beds stand against that wall.
- W10, W11 and W09 are used together in A107.

## Still open
- Nothing was tested in Unreal. Collision, interaction timing, checkpoint persistence and frame rate need the engine.
- The `TEST_` actions prove that parts move correctly. They are not cutscene animation.
- The "five walks with the signs off" test needs a fresh viewer.
- The Korean text on signs needs a native reader.
- Matching roof snow on the outbuildings is still similar from building to building.
- The hills and trees are simple shapes meant to be seen from a distance.

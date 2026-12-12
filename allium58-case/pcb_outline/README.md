# Allium58 PCB outline (DXF)

Generated from the official beekeeb Allium58 GLP KiCad boards (https://github.com/beekeeb/allium58, MIT licence, `glp/left` and `glp/right`) with `kicad_to_dxf.py`.
That repo ships only the PCB; it has no plate or case CAD.

- `allium58_left_pcb.dxf`, `allium58_right_pcb.dxf`, in mm, Y flipped (KiCad's Y points down)
- layers: `OUTLINE` (Edge.Cuts, one closed 120-vertex polyline), `SWITCH_CUTOUT` (29 x 14 mm squares at the Gateron LP socket positions and rotations), `HOLES` (7 M2 holes at their drill size)
- regenerate: `python3 kicad_to_dxf.py <board>.kicad_pcb <out>.dxf [--switch 14] [--keep-y] [--no-switches]` (`--no-switches`: board only, for a PCB body)

`../allium58 pcb plates.sc` is the plate built from these DXFs: left and right top plates, `plate_t` = 1.2 mm, right half placed 100 mm in +X from its PCB coordinates.
Each plate is 142.5 x 106.3 mm with 29 14 mm switch cutouts and 7 holes (volume 8756.9 mm3 at 1.2 mm).

`../allium58 keyboard.sc` is the full CAD copy of the keyboard (replaces the earlier bare `allium58 pcbs.sc`):
- Left/right PCB, `pcb_t` = 1.6 mm, right half +100 mm in X, with every drill from the KiCad footprints (`--pad-holes`: 3 NPTH per switch, Pro Micro pin holes, TRRS slots, JST, display header, buttons, M2 holes). Volume matches the DXF-computed 19069.7 mm3.
- 29 + 29 switches (`swr_*.dxf`, `--only-switches --switch 15 --round 1.5`), each one rounded box: 15 x 15 mm, 1.5 mm vertical corner radius (`sw_h` 9.2 mm tall, `sw_edge_r` 0.5 mm top-edge fillet), no stem. The top is 10.8 mm above the PCB bottom (9.2 mm above its top). The footprint gives positions and the 60 deg thumb key; the shape is an approximation, not a Gateron drawing.
- Pro Micro modules 18 x 33 x 1.6 + USB-C block, with `mcu_lift` 6.4 mm so the USB-C port bottom is 8 mm above the PCB top.
- Not modelled yet: hotswap sockets, diodes, TRRS jack, JST, reset/power switches, display. `../allium58 pcb plates.sc` is the switch faceplate.

Case: the `Case` body from `../allium58 print plate.sc` (floor +3 mm, 13 mm walls, USB-C gap) inserted as component "Case" and moved (26.1381, -143.9934, -3.0). The translation comes from matching its 5 screw holes to the 5 big (4.7 mm) mounting holes of the glp/left PCB (all 5 agree within 0.01 mm); the PCB bottom is at z = 0, which is z = 3.0 in the case's own frame (the top of the original zxku standoffs, since this case has none). The case's USB-C gap (`usb_gap` 13.6 mm, edges x = 144.338 and 157.938) is centred exactly on the MCU's USB-C port (x = 151.138) with 2.3 mm clearance each side. No interference with any of the 63 bodies.
Note: this case fits the PCB exported from `glp/left` (the "Left" bodies in the file); `glp/right` has no print-plate case yet.

Case standoffs: two of the five screw holes (case frame (20.2, 82.19) and (121.0, 29.19), the diagonal pair) carry posts `standoff_d` 4.5 mm (fits the PCB's 4.7 mm holes) rising `standoff_h` 5 mm from the floor top (z 1.2 -> 6.2 in the case frame), with the 2.4 mm screw hole kept through. The PCB is still modelled 1.8 mm above the floor, so the posts pass through it and stand 1.6 mm proud of its top; they locate it but do not support it.

All 58 switches (29 per side) live in one component, "Switches" (Browser: hide/show it as one object).

Case floor holes for the PCB's two plated 2.4 mm holes (the pair next to the controller): case frame (118.0, 58.9934) and (140.0, 58.9934), 2.4 mm (`cb_d`) through the 4.2 mm floor; they land exactly on the PCB holes at keyboard x = 144.138 / 166.138, y = -85.

`../allium58 faceplates 0.6mm.sc` is a copy of `allium58 pcb plates.sc` with `plate_t` = 0.6 mm (both plates, 4378.4 mm3 each).

`../allium58 print plate.sc` also holds a second faceplate, "Faceplate 0.8": the top `face2_t` (0.8 mm) of the 2.5 mm faceplate (switch cutouts and 2.4 mm holes; no switch-clip pockets or countersinks, which sit lower), placed +155 mm in X beside it with its bottom on the bed (z -3). Volume 4785.9 mm3.

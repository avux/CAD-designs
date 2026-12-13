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

`../allium58 print plate.sc` also holds "Faceplate ribbed" (+155 mm X, -115 mm Y from the 2.5 mm faceplate, like the others stored upside down: its z = -3 face is the visible top and lies on the bed). The top is `face3_t` (0.6 mm) thick with the 14 mm switch cutouts, so the keycaps clear it. Underneath it ("Ribs", sketch "Rib sketch") a web goes `pcb_gap - rib_clear` (2.5 - 0.5 = 2.0 mm) down, everywhere except a `sw_keep` (16 mm) square around each switch (the switch cutout offset by (sw_keep - 14)/2), so the plate is 2.6 mm thick on the perimeter and on the ~3 mm ribs between keys. `post_keep` (5.5 mm) reliefs clear the two case standoffs, which stand 1.6 mm proud of the PCB. `pcb_gap` is the measured gap from the PCB top to the underside of the faceplate. Volume 12003.6 mm3. STEP: `step_files_allium58/allium58 faceplate ribbed.step`.
In `../allium58 keyboard.sc` it is inserted as component "Faceplate ribbed" at its built position (turned 180 deg about Y, translated (320.2518, -149.7686, 1.7)): underside 2.5 mm above the PCB top (z 4.1), top at z 4.7, rib bottoms at z 2.1. No interference with the PCB, MCU or case. Against the switches it overlaps only the 0.6 mm top layer (the switch model is a 15 mm box, the cutout 14 mm), except the thumb key: `kicad_to_dxf.py` turns rotated footprints the wrong way (KiCad angles are counter-clockwise on screen with Y down), so the keyboard model's 60 deg thumb switch (and its drills) is mirrored. The zxku faceplate's thumb cutout is the right one, and the rib keep-out follows it.

## Known issue: thumb switch rotation is mirrored

`kicad_to_dxf.py` rotates footprint geometry with the math-convention rotation (`x' = dx cos a - dy sin a`, `y' = dx sin a + dy cos a`) in KiCad's Y-down coordinates. KiCad's footprint angle is counter-clockwise on screen, so the correct transform there is `x' = dx cos a + dy sin a`, `y' = -dx sin a + dy cos a`. Every rotated footprint therefore comes out mirrored about its own centre; positions are unaffected.

What this affects:
- the 60 deg thumb switch at (147.14, -127.0) on the left PCB (and its mirror on the right): its cutout in `sw_*.dxf`, `swr_*.dxf` and `allium58_*_pcb.dxf` sits at an edge angle of 30 deg instead of 60 deg
- in `../allium58 keyboard.sc`: the thumb switch body ("Left switch (26)" and its right-hand counterpart) and the thumb switch drills in the PCB bodies (any other rotated footprint's pad holes too)
- `../allium58 pcb plates.sc` and `../allium58 faceplates 0.6mm.sc`, which are built from these DXFs, have the thumb cutout turned the wrong way

Not affected: the zxku faceplate in `../allium58 print plate.sc` ("Faceplate", "Faceplate 0.8", "Faceplate ribbed"). Its thumb cutout matches the real board, and the rib keep-out of "Faceplate ribbed" follows it. The only interference "Faceplate ribbed" shows with the keyboard model below its 0.6 mm top layer is with the mis-rotated thumb switch.

Fix (not done yet): negate the angle (`a = -math.radians(rot)`) for the switch squares and pad offsets, regenerate the DXFs, and rebuild the thumb switch, the PCB drills and the DXF-based plates.
Counterbores on the ribbed faceplate (from its top, the z = -3 bed face): `cbr_d` 4.4 mm for low-profile M2 heads (about 4 mm wide, 1.3 mm tall). The three rib holes (no standoff under them) are "Rib bore 1-3": `cbr_depth` = `face3_t + pcb_gap - rib_clear + cbr_ext - cbr_floor` (2.8 mm) deep, leaving `cbr_floor` (1.0 mm). For that, "Rib bore boss 1-3" (`cbr_boss_d` 4.6 mm) fill from under the top layer to `cbr_ext` (1.2 mm) below the rib bottoms, with the 2.4 mm holes re-cut ("Rib bore N hole"). The bosses also close the slivers where the 4.4 mm bore crossed into the switch pockets, leaving only ~0.1 mm walls there (the switch housings are 2.40 mm from the hole centres). In `allium58 keyboard.sc` the boss bottoms (z 0.9) sit inside the PCB's 4.7 mm mounting holes, with no interference with the PCB, switches or case. The two standoff holes get "Standoff boss 1/2" under the top layer, `sb_boss_t` = `plate_to_post - face3_t` (1.7 mm) thick, down to the standoff tips; `plate_to_post` (2.3 mm, faceplate top to standoff tip) was measured on the printed parts, which is 0.8 mm more than the model's `pcb_gap` and post height give. Their counterbores ("Counterbore ribbed 4/5") are `face3_t + sb_boss_t - sb_floor` = 1.5 mm deep, leaving `sb_floor` (0.8 mm) over the posts, so a 1.3 mm head sits below the surface. Boss 2 (the one by the thumb cluster, at (173.1, 35.0)) sits in solid rib, so it is `post_keep` (5.5 mm) wide and fills the standoff relief down to the post tip. "Extrude2" (sketch "Sketch2", made in the app) adds 0.3 mm under boss 2, down to the rib bottoms; with the measured 2.3 mm that is 0.3 mm past the post tip. "Extrude3" (sketch "Sketch3", made in the app) does the same 0.3 mm under boss 1. Boss 1 (at (273.9, 88.0)) sits where three switch pockets meet (pocket corners ~1.8 mm from its centre). It is also `post_keep` (5.5 mm) wide, filling the relief so no slot is left around the counterbore, and three boxes ("Boss 1 trim, switch pocket ...") cut it back to the 16 mm switch keep-out pockets; the counterbore rim opens into those pockets in small slivers, as at the rib holes. Volume 12002.6 mm3; STEP re-exported.

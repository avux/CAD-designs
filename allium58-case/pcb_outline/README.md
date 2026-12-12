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
- 29 + 29 switches (`sw_*.dxf`, `--only-switches`) as 3 stacked boxes: lower 13.8 sq x `sw_h_lower` 4.2 (includes the 1.2 plate), top 15 sq x `sw_h_top` 5, stem 5.5 sq x `sw_h_stem` 3 = 12.2 mm above the PCB (Gateron KS-33). The footprint gives positions and the 60 deg thumb key; the box sizes are approximations, not a Gateron drawing.
- Pro Micro modules 18 x 33 x 1.6 + USB-C block, with `mcu_lift` 6.4 mm so the USB-C port bottom is 8 mm above the PCB top.
- Not modelled yet: hotswap sockets, diodes, TRRS jack, JST, reset/power switches, display. `../allium58 pcb plates.sc` is the switch faceplate.

Right case: your modified zxku right bottom (`right_std` from `../allium58 top switch plate.sc`: +3 mm floor, lettering removed, magnet hole filled) inserted as component "Right case", moved (-16.08, -143.993, -3.0) from its original frame. That translation was found by matching the case's 5 standoff holes to the right PCB's 5 big mounting holes (all 5 agree within 0.1 mm); standoff tops land on the PCB underside (z = 0). The case's curved inner wall overlaps the PCB's left edge by ~0.6 mm (29 mm3) - the case geometry itself, not an alignment error.

# Allium58 PCB outline (DXF)

Generated from the official beekeeb Allium58 GLP KiCad boards (https://github.com/beekeeb/allium58, MIT licence, `glp/left` and `glp/right`) with `kicad_to_dxf.py`.
That repo ships only the PCB; it has no plate or case CAD.

- `allium58_left_pcb.dxf`, `allium58_right_pcb.dxf`, in mm, Y flipped (KiCad's Y points down)
- layers: `OUTLINE` (Edge.Cuts, one closed 120-vertex polyline), `SWITCH_CUTOUT` (29 x 14 mm squares at the Gateron LP socket positions and rotations), `HOLES` (7 M2 holes at their drill size)
- regenerate: `python3 kicad_to_dxf.py <board>.kicad_pcb <out>.dxf [--switch 14] [--keep-y] [--no-switches]` (`--no-switches`: board only, for a PCB body)

`../allium58 pcb plates.sc` is the plate built from these DXFs: left and right top plates, `plate_t` = 1.2 mm, right half placed 100 mm in +X from its PCB coordinates.
Each plate is 142.5 x 106.3 mm with 29 14 mm switch cutouts and 7 holes (volume 8756.9 mm3 at 1.2 mm).

`../allium58 pcbs.sc` holds the two bare PCBs (outline + 7 holes, `pcb_t` = 1.6 mm, right board +100 mm in X) from `allium58_*_board.dxf`.
`../allium58 pcb plates.sc` is the switch faceplate (14 mm cutouts), not the PCB.

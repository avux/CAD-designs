# Allium58 PCB outline (DXF)

Generated from the official beekeeb Allium58 GLP KiCad boards (https://github.com/beekeeb/allium58, MIT licence, `glp/left` and `glp/right`) with `kicad_to_dxf.py`.
That repo ships only the PCB; it has no plate or case CAD.

- `allium58_left_pcb.dxf`, `allium58_right_pcb.dxf`, in mm, Y flipped (KiCad's Y points down)
- layers: `OUTLINE` (Edge.Cuts, 120 lines, closed), `SWITCH_CUTOUT` (29 x 14 mm squares at the Gateron LP socket positions and rotations), `HOLES` (7 M2 holes at their drill size)
- regenerate: `python3 kicad_to_dxf.py <board>.kicad_pcb <out>.dxf [--switch 14] [--keep-y]`

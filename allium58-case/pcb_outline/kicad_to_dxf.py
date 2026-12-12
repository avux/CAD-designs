#!/usr/bin/env python3
"""Export board outline, switch cutouts and mounting holes of an Allium58 KiCad PCB to DXF.

usage: kicad_to_dxf.py allium58.kicad_pcb out.dxf [--switch 14] [--keep-y] [--no-switches]
Units mm. KiCad's Y axis points down; --flip-y (default on) negates Y so the DXF is CAD-oriented.
Layers: OUTLINE (Edge.Cuts, one closed polyline), SWITCH_CUTOUT (square per switch), HOLES (circles), MCU (Pro Micro courtyard point).
"""
import math, re, sys

def blocks(text, head):
    """yield the text of every top-level '(head ...' s-expression."""
    i = 0
    while True:
        i = text.find("(" + head, i)
        if i < 0:
            return
        depth, j = 0, i
        while True:
            c = text[j]
            if c == "(":
                depth += 1
            elif c == ")":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        yield text[i:j + 1]
        i = j + 1

def main():
    src, dst = sys.argv[1], sys.argv[2]
    sw = 14.0
    if "--switch" in sys.argv:
        sw = float(sys.argv[sys.argv.index("--switch") + 1])
    sy = 1 if "--keep-y" in sys.argv else -1
    text = open(src).read()
    ents = []  # (layer, kind, data)
    f = r"(-?\d+\.?\d*)"
    for b in blocks(text, "gr_line"):
        if 'layer "Edge.Cuts"' in b:
            m = re.search(rf"\(start {f} {f}\) \(end {f} {f}\)", b)
            x1, y1, x2, y2 = map(float, m.groups())
            ents.append(("OUTLINE", "line", (x1, sy * y1, x2, sy * y2)))
    # chain the Edge.Cuts segments into closed polylines (KiCad endpoints differ by ~1e-6)
    segs = [e[2] for e in ents if e[0] == "OUTLINE"]
    ents = [e for e in ents if e[0] != "OUTLINE"]
    tol = 0.02
    near = lambda a, b: abs(a[0] - b[0]) < tol and abs(a[1] - b[1]) < tol
    segs = [((a, b), (c, d)) for a, b, c, d in segs]
    nloops = 0
    while segs:
        (p0, p1) = segs.pop(0)
        pts = [p0, p1]
        grew = True
        while grew and not near(pts[0], pts[-1]):
            grew = False
            for i, (a, b) in enumerate(segs):
                if near(a, pts[-1]):
                    pts.append(b)
                elif near(b, pts[-1]):
                    pts.append(a)
                else:
                    continue
                segs.pop(i)
                grew = True
                break
        closed = near(pts[0], pts[-1])
        if closed:
            pts.pop()
        ents.append(("OUTLINE", "poly" if closed else "open", pts))
        nloops += 1
    nsw = nh = 0
    for b in blocks(text, "footprint"):
        name = re.match(r'\(footprint "([^"]*)"', b).group(1)
        m = re.search(rf"\n\s*\(at {f} {f}(?: {f})?\)", b)
        x, y, rot = float(m.group(1)), float(m.group(2)), float(m.group(3) or 0)
        if "SW_Gateron" in name:
            if "--no-switches" in sys.argv:
                continue
            h = sw / 2
            a = math.radians(rot)
            pts = []
            for dx, dy in ((-h, -h), (h, -h), (h, h), (-h, h)):
                px = x + dx * math.cos(a) - dy * math.sin(a)
                py = y + dx * math.sin(a) + dy * math.cos(a)
                pts.append((px, sy * py))
            ents.append(("SWITCH_CUTOUT", "poly", pts))
            nsw += 1
        elif "HOLE" in name:
            d = re.search(rf"\(drill {f}\)", b)
            ents.append(("HOLES", "circle", (x, sy * y, float(d.group(1)) / 2 if d else 1.1)))
            nh += 1
    out = ["0", "SECTION", "2", "ENTITIES"]
    def lw(layer, pts, closed):
        o = ["0", "LWPOLYLINE", "8", layer, "90", str(len(pts)), "70", "1" if closed else "0"]
        for px, py in pts:
            o += ["10", f"{px:.6f}", "20", f"{py:.6f}"]
        return o
    for layer, kind, d in ents:
        if kind == "line":
            out += ["0", "LINE", "8", layer, "10", f"{d[0]:.6f}", "20", f"{d[1]:.6f}", "11", f"{d[2]:.6f}", "21", f"{d[3]:.6f}"]
        elif kind == "poly":
            out += lw(layer, d, True)
        elif kind == "open":
            out += lw(layer, d, False)
        else:
            out += ["0", "CIRCLE", "8", layer, "10", f"{d[0]:.6f}", "20", f"{d[1]:.6f}", "40", f"{d[2]:.6f}"]
    out += ["0", "ENDSEC", "0", "EOF"]
    open(dst, "w").write("\n".join(out) + "\n")
    print(f"{dst}: {nloops} outline loop(s) ({sum(len(e[2]) for e in ents if e[0]=='OUTLINE')} vertices, {'closed' if all(e[1]=='poly' for e in ents if e[0]=='OUTLINE') else 'OPEN'}), {nsw} switch cutouts ({sw} mm), {nh} holes")

main()

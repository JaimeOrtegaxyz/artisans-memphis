"""Generate the underside eyes artwork (alternative C, flanking the stem).

Writes eyes-C.svg (1:1 mm), eyes-C.dxf (R12, mm) and eyes-C-sheet.png (10:1),
then re-reads the DXF and prints the clearance table quoted in the spec.
Run: python3 docs/brand-architecture/eyes_C_artwork.py
(the PNG needs rsvg-convert; the DXF check uses ezdxf if installed, else a
built-in reader).

Frame: the underside as seen looking INTO the cap, front wall at the bottom.
Origin = stem axis, +Y = toward the rear wall, +X = viewer's right (= model -X).
"""
import math, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))

# Cap underside, from build_memphis.py
CEIL_HALF = 6.55      # 13.1 mm cavity at the ceiling
CEIL_R = 1.4          # ceiling corner radius
BOSS_R = 2.75         # Ø5.5 boss
RIB_HALF = 0.55       # 1.10 mm ribs
CROSS = (4.20, 1.35, 1.20)

# Mark
EYE_R = 1.10                       # Ø2.20
EYE_C = [(-4.60, 1.20), (4.60, 1.20)]
NOTCH = (15.0, 75.0)               # full pie slice to the centre, degrees from +X (view frame), same-facing
APEX_R = 0.15                      # fillet rounding the slice's tip (the solid's re-entrant corner)
ENV_R = EYE_R + 0.40               # rib/vent/fillet-free circle around each eye
RELIEF = 0.25
DRAFT = (10, 15)

RIB_SETS = {
    'i': ('Option (i): two ribs, fore-aft', [90, 270]),
    'ii': ('Option (ii): four ribs on the diagonals', [45, 135, 225, 315]),
}


def P(r, a, c=(0, 0)):
    return (c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a)))


def eye_segments(c):
    """CCW outline as (point, bulge) pairs; bulge applies to the segment leaving the point."""
    a0, a1 = NOTCH
    sweep = 360 - (a1 - a0)
    n = 4
    b = math.tan(math.radians(sweep / n) / 4)
    segs = [(P(EYE_R, a1 + sweep * k / n, c), b) for k in range(n)]
    half = math.radians((a1 - a0) / 2)
    t = APEX_R / math.tan(half)               # fillet tangent points, distance from the centre
    fillet = -math.tan((math.pi - 2 * half) / 4)  # clockwise: a concave corner of the solid
    segs += [(P(EYE_R, a0, c), 0.0), (P(t, a0, c), fillet), (P(t, a1, c), 0.0)]
    return segs


def circle_segments(c, r):
    b = math.tan(math.radians(90) / 4)
    return [(P(r, 90 * k, c), b) for k in range(4)]


def ceiling_segments():
    h, r = CEIL_HALF, CEIL_R
    b = math.tan(math.radians(90) / 4)
    pts = []
    for cx, cy, a in [(h - r, -h + r, -90), (h - r, h - r, 0), (-h + r, h - r, 90), (-h + r, -h + r, 180)]:
        pts += [(P(r, a, (cx, cy)), b), (P(r, a + 90, (cx, cy)), 0.0)]
    return pts


# ---------------------------------------------------------------- clearances
def clearances():
    cx, cy = EYE_C[1]
    d = math.hypot(cx, cy)
    out = {
        'eye to boss': d - EYE_R - BOSS_R,
        'eye to side wall': CEIL_HALF - abs(cx) - EYE_R,
        'eye to rear wall': CEIL_HALF - cy - EYE_R,
        'eye to eye (edges)': 2 * abs(cx) - 2 * EYE_R,
        'eye to rib, option (i)': abs(cx) - EYE_R - RIB_HALF,
        'eye to rib, option (ii)': min(abs(cx * math.sin(math.radians(a)) - cy * math.cos(math.radians(a)))
                                       for a in (45, 135)) - RIB_HALF - EYE_R,
        'envelope to boss': d - ENV_R - BOSS_R,
        'envelope to rib, option (ii)': min(abs(cx * math.sin(math.radians(a)) - cy * math.cos(math.radians(a)))
                                            for a in (45, 135)) - RIB_HALF - ENV_R,
    }
    half = math.radians((NOTCH[1] - NOTCH[0]) / 2)
    out['slice mouth (rim chord)'] = 2 * EYE_R * math.sin(half)
    out['slice gap reaches 0.40 at r'] = 0.20 / math.sin(half)
    out['slice tip (fillet apex) at r'] = APEX_R / math.sin(half) - APEX_R
    out['share of slice length >= 0.40'] = (EYE_R - out['slice gap reaches 0.40 at r']) / (EYE_R - out['slice tip (fillet apex) at r'])
    return out


# ---------------------------------------------------------------- SVG
def svg_path(segs, s=1.0, ox=0.0, oy=0.0):
    """y is flipped (SVG is y-down); bulges become arcs."""
    def T(p): return (ox + p[0] * s, oy - p[1] * s)
    d = 'M%.4f,%.4f' % T(segs[0][0])
    for i, (p, b) in enumerate(segs):
        q = segs[(i + 1) % len(segs)][0]
        x, y = T(q)
        if b:
            theta = 4 * math.atan(b)
            chord = math.dist(p, q)
            r = abs(chord / (2 * math.sin(theta / 2))) * s
            # CCW in y-up is clockwise on screen (sweep-flag 0); a negative bulge flips it.
            d += ' A%.4f,%.4f 0 %d %d %.4f,%.4f' % (r, r, 1 if abs(theta) > math.pi else 0, 0 if theta > 0 else 1, x, y)
        else:
            d += ' L%.4f,%.4f' % (x, y)
    return d + ' Z'


def write_svg():
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="16mm" height="16mm" viewBox="-8 -8 16 16">',
             '  <title>Underside maker\'s mark C, pie-cut eyes flanking the stem. Units mm, 1:1, viewed looking into the underside, front wall at the bottom, origin on the stem axis. Black = raised 0.25 mm (layer MARK). Red dashed = rib-, vent- and fillet-free envelope (ENVELOPE). Grey = boss and ceiling outline, reference only, not to be cut (REFERENCE).</title>',
             '  <g id="REFERENCE" fill="none" stroke="#9A9286" stroke-width="0.03">',
             '    <path id="ceiling" d="%s"/>' % svg_path(ceiling_segments()),
             '    <path id="boss" d="%s"/>' % svg_path(circle_segments((0, 0), BOSS_R)),
             '  </g>',
             '  <g id="ENVELOPE" fill="none" stroke="#E4502A" stroke-width="0.04" stroke-dasharray="0.2,0.1">']
    for k, c in enumerate(EYE_C):
        lines.append('    <path id="envelope-%s" d="%s"/>' % ('LR'[k], svg_path(circle_segments(c, ENV_R))))
    lines += ['  </g>', '  <g id="MARK" fill="#171310">']
    for k, c in enumerate(EYE_C):
        lines.append('    <path id="eye-%s" d="%s"/>' % ('LR'[k], svg_path(eye_segments(c))))
    lines += ['  </g>', '</svg>', '']
    open(os.path.join(HERE, 'eyes-C.svg'), 'w').write('\n'.join(lines))


# ---------------------------------------------------------------- DXF (R12)
def write_dxf():
    out = []
    def g(code, value): out.extend([str(code), str(value)])
    g(0, 'SECTION'); g(2, 'HEADER'); g(9, '$ACADVER'); g(1, 'AC1009'); g(9, '$INSUNITS'); g(70, 4); g(0, 'ENDSEC')
    g(0, 'SECTION'); g(2, 'TABLES'); g(0, 'TABLE'); g(2, 'LAYER'); g(70, 3)
    for name, color in [('MARK', 7), ('ENVELOPE', 1), ('REFERENCE', 8)]:
        g(0, 'LAYER'); g(2, name); g(70, 0); g(62, color); g(6, 'CONTINUOUS')
    g(0, 'ENDTAB'); g(0, 'ENDSEC')
    g(0, 'SECTION'); g(2, 'ENTITIES')
    def poly(layer, segs):
        g(0, 'POLYLINE'); g(8, layer); g(66, 1); g(10, 0.0); g(20, 0.0); g(30, 0.0); g(70, 1)
        for (x, y), b in segs:
            g(0, 'VERTEX'); g(8, layer); g(10, '%.6f' % x); g(20, '%.6f' % y); g(30, 0.0)
            if b: g(42, '%.6f' % b)
        g(0, 'SEQEND'); g(8, layer)
    for c in EYE_C: poly('MARK', eye_segments(c))
    for c in EYE_C: poly('ENVELOPE', circle_segments(c, ENV_R))
    poly('REFERENCE', ceiling_segments())
    poly('REFERENCE', circle_segments((0, 0), BOSS_R))
    g(0, 'ENDSEC'); g(0, 'EOF')
    open(os.path.join(HERE, 'eyes-C.dxf'), 'w', newline='\r\n').write('\n'.join(out) + '\n')


def check_dxf():
    """Re-read the DXF: every polyline closed, layers as expected, mark area as designed."""
    path = os.path.join(HERE, 'eyes-C.dxf')
    try:
        import ezdxf
        doc = ezdxf.readfile(path)
        auditor = doc.audit()
        polys = [(e.dxf.layer, e.is_closed, [(v.dxf.location.x, v.dxf.location.y, v.dxf.bulge) for v in e.vertices])
                 for e in doc.modelspace() if e.dxftype() == 'POLYLINE']
        others = [e.dxftype() for e in doc.modelspace() if e.dxftype() != 'POLYLINE']
        reader = 'ezdxf %s (audit errors: %d, fixes: %d)' % (ezdxf.__version__, len(auditor.errors), len(auditor.fixes))
    except ImportError:
        tok = open(path).read().split('\n')
        pairs = list(zip(tok[0::2], tok[1::2]))
        polys, others, cur = [], [], None
        for code, val in pairs:
            code, val = code.strip(), val.strip()
            if code == '0':
                if val == 'POLYLINE': cur = ['', False, []]; polys.append(cur)
                elif val == 'VERTEX': cur[2].append([0, 0, 0])
                elif val in ('SEQEND', 'ENDSEC', 'EOF'): pass
            elif cur is not None and code == '8' and not cur[0]: cur[0] = val
            elif cur is not None and code == '70' and not cur[2]: cur[1] = bool(int(val) & 1)
            elif cur is not None and cur[2] and code in ('10', '20', '42'):
                cur[2][-1]['10 20 42'.split().index(code)] = float(val)
        reader = 'built-in reader'
    def area(vs):
        a = 0.0
        for i, (x0, y0, b) in enumerate(vs):
            x1, y1, _ = vs[(i + 1) % len(vs)]
            a += (x0 * y1 - x1 * y0) / 2
            if b:
                th = 4 * math.atan(b); c = math.dist((x0, y0), (x1, y1)); r = c / (2 * math.sin(th / 2))
                a += r * r * (th - math.sin(th)) / 2   # circular segment
        return a
    layers = [p[0] for p in polys]
    assert not others, others
    assert all(p[1] for p in polys), 'open polyline'
    assert layers.count('MARK') == 2 and layers.count('ENVELOPE') == 2 and layers.count('REFERENCE') == 2, layers
    th = math.radians(NOTCH[1] - NOTCH[0])
    want = math.pi * EYE_R ** 2 * (1 - th / (2 * math.pi)) \
        + APEX_R ** 2 / math.tan(th / 2) - APEX_R ** 2 * (math.pi - th) / 2
    for p in polys:
        if p[0] == 'MARK':
            assert abs(area(p[2]) - want) < 1e-4, (area(p[2]), want)
    return reader, area([p for p in polys if p[0] == 'MARK'][0][2])


# ---------------------------------------------------------------- 10:1 sheet
INK, PAPER, RED, GRID, RIB, BOSS = '#171310', '#F3ECDC', '#E4502A', '#E2D8C4', '#C9BFAE', '#E9E0CF'


def panel(ox, oy, key, s=100):
    title, angles = RIB_SETS[key]
    L = []
    L.append('<text x="%d" y="%d" font-size="34" fill="%s">%s</text>' % (ox - 8 * s, oy - 8 * s - 30, INK, title))
    for k in range(-8, 9):
        L.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (ox + k * s, oy - 8 * s, ox + k * s, oy + 8 * s, GRID))
        L.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (ox - 8 * s, oy + k * s, ox + 8 * s, oy + k * s, GRID))
    cid = 'clip' + key
    L.append('<clipPath id="%s"><path d="%s"/></clipPath>' % (cid, svg_path(ceiling_segments(), s, ox, oy)))
    L.append('<path d="%s" fill="#FBF7EE" stroke="%s" stroke-width="4"/>' % (svg_path(ceiling_segments(), s, ox, oy), INK))
    if key == 'i':   # the current model's side ribs, removed
        for a in (0, 180):
            L.append('<g clip-path="url(#%s)"><rect x="0" y="%.1f" width="%d" height="%.1f" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="14,10" transform="translate(%d,%d) rotate(%d)"/></g>'
                     % (cid, -RIB_HALF * s, 10 * s, 2 * RIB_HALF * s, '#9A9286', ox, oy, -a))
    for a in angles:
        L.append('<g clip-path="url(#%s)"><rect x="0" y="%.1f" width="%d" height="%.1f" fill="%s" transform="translate(%d,%d) rotate(%d)"/></g>'
                 % (cid, -RIB_HALF * s, 10 * s, 2 * RIB_HALF * s, RIB, ox, oy, -a))
    L.append('<circle cx="%d" cy="%d" r="%.1f" fill="%s" stroke="%s" stroke-width="4"/>' % (ox, oy, BOSS_R * s, BOSS, INK))
    a, bx, by = (v / 2 * s for v in CROSS)
    cross = [(a, bx), (by, bx), (by, a), (-by, a), (-by, bx), (-a, bx), (-a, -bx), (-by, -bx), (-by, -a), (by, -a), (by, -bx), (a, -bx)]
    L.append('<polygon points="%s" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (' '.join('%.1f,%.1f' % (ox + x, oy - y) for x, y in cross), INK))
    for c in EYE_C:
        L.append('<path d="%s" fill="none" stroke="%s" stroke-width="4" stroke-dasharray="16,9"/>' % (svg_path(circle_segments(c, ENV_R), s, ox, oy), RED))
        L.append('<path d="%s" fill="%s"/>' % (svg_path(eye_segments(c), s, ox, oy), INK))
    L.append('<text x="%d" y="%d" font-size="26" fill="#6E665A" text-anchor="middle">FRONT WALL</text>' % (ox, oy + 7.4 * s))
    L.append('<text x="%d" y="%d" font-size="26" fill="#6E665A" text-anchor="middle">REAR WALL</text>' % (ox, oy - 6.9 * s))
    return L


def detail(ox, oy, s=300):
    c = (0, 0)
    L = ['<text x="%d" y="%d" font-size="34" fill="%s">One eye at 40:1 (both eyes identical, same-facing)</text>' % (ox - 2.0 * s, oy - 1.75 * s, INK)]
    L.append('<path d="%s" fill="%s"/>' % (svg_path(eye_segments(c), s, ox, oy), INK))
    L.append('<path d="%s" fill="none" stroke="%s" stroke-width="4" stroke-dasharray="16,9"/>' % (svg_path(circle_segments(c, ENV_R), s, ox, oy), RED))
    cl = clearances()
    notes = ['Ø %.2f disc' % (2 * EYE_R), 'full slice %g°–%g° from +X (%g°)' % (*NOTCH, NOTCH[1] - NOTCH[0]),
             'mouth %.2f at the rim' % cl['slice mouth (rim chord)'],
             'gap ≥ 0.40 from r = %.2f out (%.0f%% of the slice)' % (cl['slice gap reaches 0.40 at r'], 100 * cl['share of slice length >= 0.40']),
             'tip: R%.2f fillet, apex at r = %.2f' % (APEX_R, cl['slice tip (fillet apex) at r']),
             'red: Ø %.2f envelope (eye + 0.40)' % (2 * ENV_R)]
    for k, t in enumerate(notes):
        L.append('<text x="%d" y="%d" font-size="28" fill="%s">%s</text>' % (ox + 1.75 * s, oy - 1.0 * s + k * 44, INK, t))
    return L


def write_sheet():
    W, H = 3500, 2950
    L = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" font-family="Helvetica, Arial, sans-serif">' % (W, H),
         '<rect width="%d" height="%d" fill="%s"/>' % (W, H, PAPER),
         '<text x="80" y="80" font-size="40" fill="%s">Underside mark C, pie-cut eyes flanking the stem (full slice) — 10:1 on a 1 mm grid, viewed looking into the underside, front wall at the bottom</text>' % INK]
    L += panel(900, 1020, 'i')
    L += panel(2600, 1020, 'ii')
    L += detail(760, 2400)
    cl = clearances()
    rows = ['Eyes Ø%.2f, centres (±%.2f, +%.2f) from the stem axis.' % (2 * EYE_R, EYE_C[1][0], EYE_C[1][1]),
            'Raised %.2f mm, %d–%d° draft; artwork = footprint on the ceiling.' % (RELIEF, *DRAFT),
            'Clearance at the ceiling: boss %.2f · side wall %.2f · rib (i) %.2f · rib (ii) %.2f.' % (cl['eye to boss'], cl['eye to side wall'], cl['eye to rib, option (i)'], cl['eye to rib, option (ii)']),
            'Slice gap ≥ 0.40 from r = %.2f; inside that, an R%.2f rounded tip.' % (cl['slice gap reaches 0.40 at r'], APEX_R),
            '',
            'Grey fill = ribs, 1.10 mm. Grey dashed in (i) = the current model\'s side ribs, removed.',
            'Red dashed = envelope: no rib, vent, gate or fillet inside.',
            'Black = raised. Boss Ø5.50 and MX cross for orientation only;',
            'boss and ceiling outline are reference, not artwork.']
    for k, t in enumerate(rows):
        L.append('<text x="1900" y="%d" font-size="30" fill="%s">%s</text>' % (2060 + k * 54, INK if k < 4 else '#6E665A', t))
    L.append('</svg>')
    svg = os.path.join(HERE, '.eyes-C-sheet.svg')
    open(svg, 'w').write('\n'.join(L))
    subprocess.run(['rsvg-convert', svg, '-o', os.path.join(HERE, 'eyes-C-sheet.png')], check=True)
    os.remove(svg)


if __name__ == '__main__':
    write_svg(); write_dxf(); write_sheet()
    reader, a = check_dxf()
    print('DXF OK via %s; eye area %.4f mm²' % (reader, a))
    for k, v in clearances().items():
        print('%-34s %.3f mm' % (k, v) if 'share' not in k else '%-34s %.0f%%' % (k, 100 * v))

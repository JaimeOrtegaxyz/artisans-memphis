# Underside maker's mark — specification for tooling

**Project:** Memphis artisan keycaps (four 1u MX-compatible caps, 18 × 18 mm footprint).
**Revision:** B, 2026-10-13. Supersedes revision A (same day), which used the chop in a front pocket. The mark is now the **pie-cut eyes, one on each side of the stem**; the chop stays as a documented fallback (section 10).
**Files:** `eyes-C.dxf` (R12, mm, layers `MARK`, `ENVELOPE`, `REFERENCE`), `eyes-C.svg` (1:1, mm), `eyes-C-sheet.png` (10:1 review sheet, both rib options), `eyes-C-underside.png` and `eyes-C-underside-detail.png` (renders of the caps with the mark in place, rib option (i), viewed as in section 4). Generator: `eyes_C_artwork.py`.

## 1. What it is

Two small raised eyes on the ceiling of the keycap cavity (the underside of the roof), one each side of the stem boss, identical on all four designs. When the cap is turned over, the boss sits between them as the nose, and the underside reads as a face. Single material, flat-topped relief, no color, no text.

## 2. Artwork

| Item | Value |
|---|---|
| Each eye | Ø2.20 mm disc with one **full pie slice** cut out to its centre (a Pac-Man; both eyes identical) |
| Slice | 60°, from 15° to 75° measured counter-clockwise from the +X axis of the drawing (i.e. opening toward the upper right as drawn) |
| Slice mouth at the rim | 1.10 mm |
| Slice tip | rounded with an **R0.15 mm fillet** centred on the bisector; the tip ends 0.15 mm from the eye centre, so it still reads as a point |
| Gap | ≥ 0.40 mm from r = 0.40 mm out to the rim, i.e. 74 % of the slice's length; inside r = 0.40 it narrows into the R0.15 tip |
| Smallest feature (solid) | none below 0.60 mm |
| Other corners | the two rim corners are drawn sharp; tool radii up to 0.10 mm are acceptable |
| Filled areas in the DXF/SVG | raised material (closed polylines on layer `MARK`; arcs are true arcs, as polyline bulges in the DXF) |

The artwork is the **footprint on the ceiling** (the base of the relief). Do not scale it. The narrow tip is deliberate (section 6 covers how it fills). If the process cannot hold the R0.15 tip, it may round to R0.20 at most. If it cannot hold that, say so and we will revise the artwork, not coarsen it.

## 3. Relief

| Item | Value |
|---|---|
| Type | **Raised** on the part (pockets in the bottom-mould core), for top-up casting; see section 6. If you cast underside up: **recessed**, same artwork, 0.20 mm deep. Raised is preferred because a plateau catches light on gloss. |
| Height | 0.25 mm nominal (0.20–0.30 acceptable) |
| Side draft | 10–15°, taken inward from the footprint (the flat top is about 0.05 mm smaller all round) |
| Top | flat, same finish as the surrounding ceiling; no texture |
| Edges | as sharp as the process allows; no fillet larger than 0.05 mm at the top edge |

## 4. Position and orientation

The drawing is the underside **as seen looking into the cap, front wall at the bottom of the sheet**. Origin = stem axis. +Y points to the rear wall. +X is the viewer's right. (In the model's own top-down frame the viewer's right is model −X; the eyes are symmetric left–right in position, so only the slice direction depends on this.)

| Item | Value |
|---|---|
| Left eye centre | (−4.60, +1.20) mm |
| Right eye centre | (+4.60, +1.20) mm |
| Centre spacing | 9.20 mm (7.00 mm between eye edges) |
| Height on the ceiling | the flat ceiling at 8.20 mm above the skirt bottom (model Z) |
| Orientation | **same-facing**: both slices open toward the upper right as seen looking into the underside |

- The eyes sit 1.20 mm toward the rear of the boss centre, so the boss reads as a nose below the eye line, not a snout between two bolts.
- **Same-facing, not mirrored.** In the house's pie-cut grammar the slice is a highlight from one light, so both eyes carry it on the same side and the face glances up and to its right. Mirrored slices either both point at the boss (cross-eyed, looking at its own nose) or both point outward (vacant), and they turn the eyes back into two symmetric ornaments. Same-facing also gives a free handedness check: a mirrored mould makes the face glance to the left. **Please confirm handedness on the first sample.**
- Same position and orientation on all four designs. "Front wall" means the wall nearest the typist; the base shell itself is symmetric, so orientation follows the decoration on each cap's top.

## 5. Ribs (change to the current model)

**Correction to revision A:** the current prototype model has four 1.10 mm ribs running **from the boss to the wall midpoints** (front, rear, left, right), not on the diagonals as revision A stated. The left and right ribs run straight through both eye positions, so they must go. Two acceptable rib plans:

- **(i) Two ribs, fore-aft (preferred).** Keep the front and rear ribs, delete the left and right ones. Each eye sits in an open half-ceiling with no rib wall beside it, so raking light reaches it from either side. Eye-to-rib clearance 2.95 mm. Buttressing stays in the fore-aft plane, where a typing finger loads the cap off-axis.
- **(ii) Four ribs on the diagonals.** Boss to corner fillets, same 1.10 mm section and sloped underside. Keeps four-way support if your material wants it. Eye-to-rib clearance 0.75 mm; the 2.3 mm rib walls shade the eyes from some light angles.

Ribless is also acceptable if your material and wall/roof thicknesses do not need ribs; say so.

**Envelopes.** Each eye has a **Ø3.00 mm circular envelope** (eye + 0.40 mm), red dashed on layer `ENVELOPE`. Nothing goes inside it: no rib, escape hole, gate, fillet run-out or witness mark. Both rib plans clear it (option (ii) by 0.35 mm). Nothing else about the cavity, boss, socket or walls changes because of the mark; socket dimensions are tuned for fit separately.

## 6. Casting orientation, relief direction and escape holes

Your mail of 2026-10-12 says we can pattern the bottom mould and asks for escape holes. Here is how we read your photos (`docs/supplier/facfox-2026-10-12/`). Please correct anything we got wrong.

**Orientation.** The cast part in your second photo carries its branching sprue on top of the dome and ball-ended vent stalks on the shoulders. So the cap is cast **top up**, with the bottom mould underneath, its core rising into the cap from below. In that position the cavity ceiling (where the eyes go) is the **upward-facing top of the core**. The eye pockets in the core are 0.25 mm dips in a floor under the resin, so the resin runs down into them and the air rises away through the part. They cannot trap air.

**Relief direction, therefore:** keep the eyes **raised 0.25 mm on the part**, as 0.25 mm pockets in the core. No vents are needed for the eyes in this orientation. **If you actually cast with the bottom mould on top** (underside up), the pockets would become inverted cups. In that case switch to **recessed eyes, 0.20 mm deep** (same artwork, as bosses on the core), which cannot trap air either way. Do not vent the eyes. A vent stub inside the envelope would deface the mark, and no vent, gate or riser may touch either Ø3.00 mm envelope.

**The slice tip.** Cast top up with raised eyes, the slice is an uncut tongue of core inside the eye pocket. The narrow part (under 0.40 mm, the inner 0.25 mm of the slice) is mould material, not a resin channel. The resin around it is wide and the pocket opens upward, so there is no fill or air risk. The only risk is the printed tongue's tip rounding or chipping, which is acceptable up to R0.20. Cast underside up with recessed eyes, the slice becomes a 0.20 mm deep groove in the core's boss, with a dead-end tip. It is open sideways along its whole length, so pressure casting fills it. Without pressure, a micro-bubble could leave the tip short. Tell us if you do not pressure-cast and we will open the tip to R0.20. Even then, no vent.

**Ribs.** The rib slots in the core are open upward when cast top up, so they need no vents. Cast underside up, each rib's free edge slopes steadily up toward the boss (6.05 mm next to the boss, 7.7 mm at the wall, in part height). Air in a rib slot therefore climbs into the boss volume, which your stem set-up already vents. If you still want rib vents, use one per rib: **Ø0.6 mm channel** on the rib centreline at the boss end (3.0 mm from the stem axis), rising straight through the core to its outer face, ending in a **Ø1.5 mm ball** reservoir (your stalk style). That vent stays ≥ 0.8 mm outside both eye envelopes under either rib option.

**Top-side vents** stay as your usual practice: the high points of each design are the dome and arch crown (ARCH), the cylinder top (ZIGZAG), the rails (DISC) and the stair top (STAIRS). The mark does not change them.

**What we think your existing features are** (please confirm):
- The tall pins in the centre cup are the stem core and its vent at the boss.
- The round posts around the perimeter are registration pegs or skirt-line risers.
- The sprue tree and ball stalks in the second photo are the top-side inlet and vents.

**Your mould vs our model.** The pattern visible on the floor of the core in your photo does not match our part, so please cut the underside from our files, not from that insert. It shows thin lines: one bar each side of the stem ending in a loop, and three-pronged fans toward the corners. Our model has 1.10 mm wide, 2.3 mm deep buttress ribs, and its side bars sit exactly where the eyes go. We also could not match the four round pins in the stem cup to our cross socket (4.20 mm long, 1.35 / 1.20 mm arms, 4.20 mm deep, Ø5.50 boss). Please confirm the socket comes from our dimensions.

## 7. Clearances (as drawn)

| Between | Clearance |
|---|---|
| Eye and boss (Ø5.50) | 0.90 mm |
| Eye and side wall (ceiling edge) | 0.85 mm |
| Eye and rear wall | 4.25 mm |
| Eye and rib, option (i) | 2.95 mm |
| Eye and rib, option (ii) | 0.75 mm |
| Envelope and boss | 0.50 mm |

All are measured on the ceiling at the footprint, and all are ≥ 0.40 mm even after a 0.30 mm root fillet at the boss or the wall.

## 8. Full-travel check

Our numbers, from the model (please confirm in CAD with the intended switch):

- The switch's stem and slider stay inside the boss footprint. The eyes start 0.90 mm outside the boss, so the stem cannot reach them in plan.
- Outside the boss, the highest switch surface is the housing top. At bottom-out (4.0 mm) the model puts it about 0.6–0.8 mm above the skirt bottom (the boss dips 0.2–0.4 mm into the housing opening).
- The eyes' lowest point is at 7.95 mm (ceiling 8.20 minus 0.25 relief), so there is about **7.2 mm of vertical clearance**. The ribs remain the governing features: their lowest edge is at 6.05 mm next to the boss (about 5.3 mm clear), and at the eyes' radius the rib underside is still 0.74 mm below the eyes' lowest point.
- So the eyes add no new travel constraint. Please state it as checked and report the minimum remaining clearance (ribs included) with your switch and tolerances.

## 9. Tolerances and acceptance

| Item | Tolerance |
|---|---|
| Eye position relative to stem axis | ± 0.15 mm each eye |
| Relief height | 0.25 ± 0.05 mm |
| Eye diameter | ± 0.05 mm |
| Slice | gap ≥ 0.40 mm from r = 0.40 mm outward as cast; tip radius ≤ 0.20 mm; no flash in the slice |
| Slice rotation | ± 3° |
| Completeness | both slices open to the tip and crisp on every cap; both eyes at the same height |

Acceptance on the first finished sample: photograph the underside of each design under raking light. The two slices must be visible at arm's length, and both must face the same way, toward the upper right with the front wall nearest you.

## 10. Fallback artwork B (only if we tell you to use it)

If the eyes cannot be held, the fallback is the chop: `chop-B.dxf` / `chop-B.svg`, a 3.00 × 3.00 mm rounded square (0.45 mm ring, 0.65 / 0.20 mm corner radii) around a 1.30 × 0.45 mm plus, 0.40 mm gap. It is cut once, upright with the front wall at the bottom. Its position depends on the rib plan:

- **Option (i), fore-aft ribs:** centred at **(+3.60, −3.60)**, in the front-right quarter. Clearances: boss 0.49, walls ≥ 1.0, front rib 1.55 mm.
- **Option (ii), diagonal ribs:** centred at **(+4.65, 0)**, the viewer's right of the boss. Clearances: boss 0.40, side wall 0.40, ribs 0.89 mm. This is exactly at the floor, so no root fillet is allowed beside it.

Either way the rib plan does not change for B. Same relief, draft, tolerances and checks as above. (Revision A put it in a front pocket; under option (i) that is where the front rib now runs.)

## 11. What we need back

1. Confirmation that the process holds the Ø2.20 mm eyes, the 60° slice and its R0.15 tip at 0.25 mm relief, or your minimums.
2. Raised or recessed, and your reason.
3. Rib plan: (i) fore-aft, (ii) diagonals, or ribless, with your wall and roof thicknesses.
4. Casting orientation (top up or underside up) and where the escape holes go (section 6), marked on a copy of the sheet if possible.
5. Confirmation that the core and socket are cut from our model, not your stock insert (section 6).
6. The full-travel clearance figure from section 8.
7. One marked fit-test base before the decorated set.

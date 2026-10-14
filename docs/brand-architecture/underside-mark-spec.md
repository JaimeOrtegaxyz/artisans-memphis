# Underside maker's mark — specification for tooling

**Project:** Memphis artisan keycaps (four 1u MX-compatible caps, 18 × 18 mm footprint).
**Revision:** A, 2026-10-13. Supersedes nothing; this is the first mark spec.
**Files:** `chop-B.dxf` (R12, mm, layers `MARK` and `ENVELOPE`), `chop-B.svg` (1:1, mm), `chop-B-sheet.png` (10:1 review sheet).

## 1. What it is

A small raised maker's mark on the ceiling of the keycap cavity (the underside of the roof), identical on all four designs. It is a flat-topped relief silhouette, single material, no color, no text.

## 2. Artwork

| Item | Value |
|---|---|
| Overall | 3.00 × 3.00 mm rounded square |
| Ring stroke | 0.45 mm |
| Outer corner radius | 0.65 mm |
| Inner corner radius | 0.20 mm |
| Center plus | 1.30 mm long, 0.45 mm arm width |
| Smallest feature | 0.45 mm (ring and plus arms) |
| Smallest gap | 0.40 mm (plus tip to ring) |
| Filled areas in the DXF/SVG | raised material (closed polylines on layer `MARK`; the ring is outer minus inner) |

Do not scale the artwork. If your process cannot hold a 0.40 mm gap, say so; we will supply a revised artwork rather than accept a coarsened one.

## 3. Relief

| Item | Value |
|---|---|
| Type | **Raised** on the part (engraved into the core). If your process strongly prefers recessed, propose it; the same artwork applies at 0.20 mm deep. |
| Height | 0.25 mm nominal (0.20–0.30 acceptable) |
| Side draft | 10–15° |
| Top | flat, same surface finish as the surrounding cavity ceiling; no texture |
| Edges | sharp as the process allows; no fillet larger than 0.05 mm at the top edge |

## 4. Position and orientation

- Location: the **front pocket** of the cavity ceiling, i.e. the area between the central boss and the front wall (the front wall is the lower, shorter wall of the cap as mounted; the roof slopes toward it).
- Centered left–right on the cap axis. Radially, centered in the reserved envelope (section 5).
- Orientation: the mark **reads correctly when looking straight into the underside** with the cap's front wall nearest the viewer. In the DXF, +Y points toward the boss (cap center) and −Y toward the front wall; the bottom edge of `chop-B-sheet.png` is the front wall. Please confirm handedness on the first sample; mirrored chops are the common mould error.
- Same pocket and orientation on all four designs.

## 5. Reserved rib-free pocket (change to the current model)

The current prototype model carries four radial roof ribs on the diagonals (1.1 mm wide, from the Ø5.5 mm boss to the corners). For production:

- The front pocket must be **rib-free across a 6.0 × 3.0 mm envelope** centered on the cap axis, radially between the boss and the front wall. Two acceptable rib plans, your choice:
  - **(i) Three ribs, rotated.** Ribs run from the boss to the midpoints of the rear, left and right walls (0°, ±90° from the rear axis); no rib toward the front wall. The whole front half of the ceiling is clear.
  - **(ii) Ribless.** A solid roof with no ribs, if your material and wall/roof thicknesses do not need them.
  The current diagonal ribs are not acceptable as-is: at the boss they leave less than 5 mm between them in the front pocket.
- Envelope: 6.0 mm (left–right) × 3.0 mm (boss-to-wall), with ≥ 0.40 mm clearance from the boss cylinder and from the inner front wall. Shown as the red dashed rectangle on layer `ENVELOPE`.
- Nothing else about the cavity, boss, socket or walls changes because of the mark. Socket dimensions remain per the model and are to be tuned for fit separately.

## 6. Tolerances and acceptance

| Item | Tolerance |
|---|---|
| Mark position relative to cap axis | ± 0.20 mm |
| Relief height | 0.25 ± 0.05 mm |
| Feature widths | ± 0.05 mm; no feature below 0.40 mm, no gap below 0.35 mm as cast |
| Rotation | ± 2° |
| Completeness | all four corners of the ring and all four plus tips fully formed on every cap; no flash bridging the 0.40 mm gap |

Acceptance on the first finished sample: photograph the underside of each design under raking light; the mark must be readable at arm's length.

## 7. Clearance check requested

Before cutting the mould, confirm in CAD that with the intended MX-style switch at **full 4.0 mm travel**, including stem and housing tolerances, nothing in the switch housing contacts the mark, the remaining ribs, or the cavity ceiling. The mark sits ≥ 2 mm above the lowest rib edge in the current model, so interference is not expected, but please state it as checked. Report the minimum remaining clearance.

## 8. What we need back

1. Confirmation that the process holds 0.45 mm features and 0.40 mm gaps at 0.25 mm relief, or your minimums.
2. Raised or recessed, and your reason.
3. Rib plan for the production cap (three ribs with rib-free front pocket, or ribless), with wall and roof thicknesses.
4. The clearance figure from section 7.
5. One marked fit-test base before the decorated set.

## 9. Alternative artwork C (only if we tell you to use it)

The default artwork is section 2. We may substitute `eyes-C.dxf` / `eyes-C.svg`: two Ø2.00 mm discs on the same centreline, centres 2.80 mm apart (0.80 mm between discs), each with a notch from 20° to 70° measured from the +X axis toward the boss, notch mouth 0.85 mm at the rim, apex truncated at r = 0.50 mm (inner edge 0.42 mm). Overall 4.80 × 2.00 mm. Same relief, draft, position, orientation, tolerances and clearance check as sections 3–7; the notch is the smallest gap (0.42 mm). Quote it as the same operation; please flag if the notch is harder to hold than the chop's 0.40 mm gap.

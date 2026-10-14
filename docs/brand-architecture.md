# Brand architecture: Memphis keycaps, Graph-Paper Universe mats, SONA

**Status:** working memo, 2026-10-13; decisions recorded the same day (see "Decisions taken" below). Nothing here renames a repo, a product or a folder. The one thing on a clock is the underside mark (section 3), because the supplier confirmed the mould can carry it and the keycaps are being redone anyway.

Sketches referenced below live in [`brand-architecture/`](brand-architecture/). The concept sheets are rough; the chop artwork and the [tooling spec](brand-architecture/underside-mark-spec.md) are supplier-ready.

## Decisions taken, 2026-10-13

1. **Architecture: a house of products, on the Rama Works model.** One house (name pending) that manufactures the keyboard, the mats and the artisan caps, the way Rama Works made the Kara and its other boards plus objects around them. SONA (or its cleared successor name) is a **product name under the house**, not the parent. This is architecture (b), endorsed, with the house kept visible enough that it can grow toward (a) if the products earn it. Section 2 is written against this model.
2. **Two names, one search.** A house name and a keyboard model name, cleared separately, launched as "[Model], by [House]".
3. **Character: undecided.** The megaphone-switch character reads as musical and may fit SONA as its icon, but SONA has nothing visual decided yet, and if SONA adopts it the whole house would have to work under that assumption. For now it stays mats-adjacent.
4. **This mould gets the neutral chop (B).** Rounded-square cartouche around a plus stem; letterless; keeps every option above open. **Stem and bell (A) becomes the pick if SONA adopts the character**; it would then go into a later tool, not this one.
5. **Pie-cut eyes (C) evaluated at Jaime's request** (3.5): manufacturable at Ø2.0 mm, artwork supplied, but it commits the house to a character-led identity before SONA has decided, so the recommendation stays B. House tone recorded in 3b: playful character, rigorous craft.
6. **Ribs are redone for the mark:** a rib-free front pocket with a 6 × 3 mm envelope (three ribs rotated to the rear/left/right wall midpoints, or ribless, supplier's call). Spec, SVG and DXF in `brand-architecture/`. *(Superseded by 7.)*
7. **2026-10-13, later the same day: the mark is the eyes (C), one on each side of the stem.** This supersedes 4 and 6. The boss sits between the eyes as the nose. The eyes are Ø2.20 mm Pac-Man discs (a full 60° slice to the centre with an R0.15 tip, per Jaime's follow-up) at (±4.60, +1.20) mm from the stem axis, with both slices facing the same way (upper right as seen looking into the underside), so the face reads as one glance. Ribs: the model's ribs actually run to the wall midpoints, not the diagonals as written in 3.1. Its side ribs cross the eye positions, so the plan is **(i) fore-aft ribs only (preferred)** or **(ii) four diagonal ribs**, with ribless allowed if the supplier wants it. Every clearance is ≥ 0.75 mm, and the eyes add no full-travel constraint. Chop B stays as the documented fallback. FacFox (mail of 2026-10-12, in `supplier/`) cuts the eyes into its printed bottom mould. Its photos suggest top-up casting, so the eyes stay raised (pockets in the core, no air trap and no vents). If FacFox casts underside up, they switch to recessed 0.20 mm. The pattern in FacFox's sample mould is not our rib layout; spec §6. Spec revision B, artwork and renders are in `brand-architecture/` (`underside-mark-spec.md`, `eyes-C.*`). Per 3.5 this puts a character's face on the house's own signature. The house-level question (decision 3) stays open, but 3b's line about the chop being "deliberately not a character" no longer holds for this mould.

---

## 1. What the three products are, and how each one currently looks

### Memphis artisan keycaps (this repo)

Four coordinated 1u MX-compatible sculptural caps for an isolated 2×2 cluster: arch + dome on dalmatian cream, black zigzag + lilac cylinder on mustard, cream disc + three black rails on cobalt, lilac staircase on vermilion. The [creative brief](../artisans-memphis-creative-brief.md) names the register exactly: "playful, collectible, and designed, not chaotic or novelty-driven", with a "slightly toy-like personality refined by clean construction and a glossy finish". The visual voice is **Memphis Milano translated into cast resin**: saturated opaque solids, softened radii, black as a precise accent, no outlines, no faces, no text, satin-to-gloss. The hero render ([`output/memphis-keycaps.png`](../output/memphis-keycaps.png)) reads as four small sculptures, not as characters. The underside ([`output/Memphis_Underside.png`](../output/Memphis_Underside.png)) is an open tapered cavity, Ø5.5 mm boss, four diagonal ribs. Supplier talks are live; the RFQ package in `../artisans-memphis-manufacturer-outreach/` presents the project under Jaime's own name with no brand.

### Graph-Paper Universe desk mats (`keymats-graph-paper-universe`)

An illustrated asset library (1101 active PNGs; 336 approved core assets) for keyboard-culture desk mats. The [style bible](../../../keymats-graph-paper-universe/docs/style/graph-paper-universe-style-bible.md) is explicit and mature: "bright, hand-inked cartoon world", thick wobbly ink contours, flat screen-print spot color on warm cream (`#F3ECDC` / `#171310` plus mustard, tomato, grass green, bubblegum, cyan, purple, orange), hard slab shadows, rubber-hose character logic, "deliberately odd but controlled proportions". The character cast is already defined: **thockophones** (a mechanical switch housing fused with a gramophone horn, pie-cut eyes; 20 character studies, IDs 1187–1206) and **keycap characters** (40 studies, 1207–1246). Four logo labs plus Character Logo Studies I have produced several hundred mark candidates; none is approved. Earlier favourites on record: 163, 217, 366, 397, 401, 419 ("The Thockophone", the clearest statement of the megaphone-switch idea) and 446. 1294 "Paper Megaphone" is the reduced black/cream logo-mode version of the same creature. This is the only one of the three projects with a developed, documented visual language.

### SONA (`sona-the-musical-keyboard`)

A mechanical keyboard with a real mini-piano keybed and an onboard speaker in one molded body. Two registers, decided 2026-08-28 in [`PRODUCT.md`](../../../sona-the-musical-keyboard/PRODUCT.md): **sona40, "the good toy"** (mid-century European toy manufacturing: Naef, Brio, early Playmobil; saturated molded plastic, 12 mm rolled rim, chunky and dense) and **SONA65, "the playful premium device"**. Shared family traits: 70s–80s consumer-electronics optimism, matte molded plastic, white key field with a few accent keys in red / blue / yellow / green, pill speaker grille, a chassis colorway family. The current render ([`sona40-current.jpg`](../../../sona-the-musical-keyboard/CONCEPT%20IMAGES/sona40-current.jpg)) shows a forest-green shell with a small rectangular "SONA" badge. SONA is a codename with a **forced rename** before anything public (live trademark conflicts, FOUNDATION §1). It is the only product headed for a crowdfunding campaign, which matters for everything below.

### What they share, honestly

- **The switch cross.** All three sit on, draw, or house the MX plus-stem. It is the one physical object literally common to the family.
- **A toy register done seriously.** Memphis: "toy-like personality refined by clean construction". sona40: "a well-made toy, never a cheap one". Mats: "collectible screen-printed stickers". Same sentence three times.
- **Primary-ish color on a calm field.** Memphis's cream/mustard/cobalt/vermilion/lilac; the mats' mustard/tomato/cyan/green on cream; SONA's red/blue/yellow/green accents on white keys. Not the same palette, but the same attitude: a few saturated solids, lots of quiet ground.
- **Desk residency.** Each is an object that lives permanently under the hands. This is where Jaime's design thread (physical bodies, daily impermanence, consent as structure) genuinely applies: these are bodies on a desk, handled daily, and the keycap is the one you can lift off and look under. I use that only for the mark's placement logic in section 3; it does not change the architecture.

### Where they genuinely differ

Memphis has **no ink line, no face, no cream canvas, and a gloss finish**. The mats are built entirely out of ink line, faces, and cream. SONA sits in between: molded, matte, faceless, but with a toy character that could carry a mascot on packaging. Any umbrella voice has to be defined at the level of attitude (color, toy-register, object-as-character) and not at the level of the mats' ink style, or Memphis cannot live under it.

---

## 2. Three architectures, applied

Working placeholder for the umbrella: **"the House"**. Not a name.

**Chosen 2026-10-13: (b), as a house of products.** The reference is Rama Works: a maker's house whose name sits on the box and the badge, with the Kara, the M60, the Koyu and a drawer of small objects each carrying its own product name underneath. Applied here: the House makes "[Model]" (the keyboard, currently codenamed SONA), the Graph-Paper Universe mats, and the Memphis artisan collection. Each product keeps its own name and its own face; the House is the constant signature. The three options are kept below for the record and because the (a)/(b) boundary is where the house name will be tested when the keyboard campaign copy is written.

### (a) Branded house: one umbrella brand

- **Customer sees:** one name and one mark on every box, mat, cap and campaign. Products are "House Memphis" (or "Memphis, a House collection"), "House mats" / "Graph-Paper Universe by House", and the keyboard is "House [model]". The character family is the House's cast and appears everywhere, including on Memphis packaging (never on the Memphis caps themselves).
- **What Memphis is called:** a collection name under the House. Note that "Memphis" alone is the name of a design movement and is effectively unownable; as a collection name under a parent that is fine, as a standalone brand it is weak.
- **What SONA is called:** House + model name. SONA (or its successor) is a model, not a brand.
- **Switching cost later:** highest. The House name must be found, cleared and committed **before the keyboard campaign**, because the campaign is the first public act and prints the name on everything. If the name is wrong, all three products carry the mistake.
- **Fit with the character family:** strongest. The thockophone and keycap characters become the House cast; SONA's toy register and the mats' sticker world are the same thing at two densities.
- **Cost to Memphis:** real but containable. Memphis keeps its own face (the caps and their hero photography stay pure Memphis); the House appears only on packaging, the underside, and the shop page. Codex's point stands: distinct aesthetics do not require separate brands.

### (b) Endorsed: product brands plus a shared maker's signature

- **Customer sees:** the product name big, the maker small. "Memphis by House", "[Keyboard name], by House", "Graph-Paper Universe, by House". The signature is a small glyph plus (eventually) a short name, like a potter's chop or a toy maker's stamp on the underside of a wooden toy.
- **What Memphis is called:** Memphis (or whatever the collection ends up as), with the chop underneath.
- **What SONA is called:** its own cleared name, presented as "[name], by House". The House name can be found on the same timeline as the SONA rename, because both must exist before the campaign.
- **Switching cost later:** low now, medium later. Moving from (b) to (a) means promoting the chop and the maker name to the front of the box; nothing is reprinted that was not going to be reprinted anyway. Moving from (b) to (c) means dropping a small glyph. The one irreversible piece is the mould, which is why section 3 designs the glyph to be the same object under (a) and (b).
- **Fit with the character family:** good, with one rule. The character family lives in the mats and on SONA's toy-register packaging; the chop is the family **reduced to a glyph**, so Memphis carries the lineage without carrying the cartoon.

### (c) Fully separate

- **Customer sees:** three unrelated brands. Memphis, the keyboard under its own name, the mats under theirs. Nothing links them except Jaime's name in the "about" page.
- **Switching cost later:** cheapest today, most expensive later. Each product has to earn its own audience; the keyboard campaign's attention does nothing for the caps or mats; a later umbrella has to be introduced retroactively ("these were always us").
- **Fit with the character family:** the family serves the mats, and maybe SONA packaging, and nothing else. The underside mark becomes a Memphis-only maker's chop with no obligation to anything.

### Side-by-side

| | (a) Branded house | (b) Endorsed | (c) Separate |
|---|---|---|---|
| Name decisions needed before the campaign | House name (one search, high stakes) | Maker name + keyboard model name (one search, two outputs) | Keyboard name only |
| Memphis's visual independence | Kept on the object; House on packaging | Kept; chop underneath | Total |
| What the underside mark is | The brand mark | The maker's signature | A Memphis chop |
| Campaign attention flows to | Everything | Everything, if the box says "by House" | The keyboard only |
| Regret if the umbrella turns out wrong | High | Low | n/a |
| Character family's reach | Whole house | Mats + SONA packaging; glyph elsewhere | Mats |

---

## 3. The underside mark, decoupled from the architecture

The mark has to be the **same physical object** whether Jaime later picks (a) or (b). That forces four design rules before any drawing:

1. **Letterless.** No initial, no wordmark. The umbrella name does not exist and the keyboard name is being replaced; a letter in the mould pre-empts both.
2. **A silhouette, not a drawing.** Solid filled masses, no outlines, no eyes, no interior lines. At this size in single-color relief, only a silhouette survives casting, and only a silhouette reads on glossy cobalt as well as on cream.
3. **Process-neutral.** One artwork that works raised or recessed, in resin, PolyJet, injection or CNC-engraved metal, so the supplier's process choice does not reopen the design.
4. **Signature-grade, not logo-grade.** It is a chop. If it is later promoted to the front of a box it will be redrawn bigger, with room for the detail the mould cannot hold. Codex's objection that "the mould deadline is dictating a permanent identity" is right only if the chop is treated as the final logo; it should not be.

### 3.1 Form constraints from the actual cap

Numbers from `build_memphis.py` and `MODEL_NOTES.md`; see [`brand-architecture/underside-pocket-plan.png`](brand-architecture/underside-pocket-plan.png).

| Constraint | Value | Consequence |
|---|---|---|
| Cavity at the roof | ~13.1 mm square, tapering outward to 14.7 mm at the skirt | The flat ceiling is ~13 × 13 mm minus the boss and ribs |
| Boss | Ø5.5 mm, cross 4.20 × 1.35/1.20 mm | The boss face is all socket; no room for a mark there |
| Ribs | four, 1.1 mm wide, ~~on the diagonals~~ **to the wall midpoints** (corrected 2026-10-13; the trapezoid-pocket analysis that follows was done for diagonals and is history), from r = 2.4 mm; 2.3 mm tall below the roof | They divide the ceiling into four trapezoid pockets, each ~3.8 mm radial × 5–9 mm tangential, sunk 2.3 mm between rib walls |
| Usable envelope in one pocket (0.5 mm clearance from boss, ribs and wall) | ~2.8 mm radial × 4.2 mm (inner edge) to 6.4 mm (outer edge) tangential | Only a short, wide, **fan-shaped** mark fits the current geometry; a 3 × 3 chop barely fits; a 5.5 mm landscape mark does not |
| Skirt rim at the bottom | ~1.5 mm wide | Too narrow for a glyph; a 0.8 mm dot or notch at most |
| Roof thickness | ~1.85 mm | A recessed mark must stay ≤ 0.3 mm deep; a raised one costs nothing structurally |
| Switch travel | 4 mm; boss already dips 0.2–0.4 mm into the housing at bottom-out | A roof-mounted mark sits 2.3 mm above the lowest rib edge. If the ribs clear the housing, a ≤ 0.3 mm mark on the roof clears by > 2 mm. **Still run the full-travel clearance check in CAD and on marked vs unmarked samples**; "fits in plan view" is not clearance |

Because the caps are being redone anyway, the honest recommendation is to **spec the mark envelope as a requirement of the redo** rather than squeeze it into the current pockets: reserve a rib-free front pocket (so the mark reads upright when the cap is held with its front edge toward you) with a **6 × 3 mm envelope**, and either rotate the ribs so three run to the rear, left and right wall midpoints, or go ribless if the supplier's material allows. The current diagonal ribs leave under 5 mm between them at the boss, so "keep three of the four" does not work. **Decided 2026-10-13: redo the ribs.** The fan variant below is kept only as history.

### 3.2 Relief spec (works for cast resin, PolyJet, injection and engraved metal)

- **Raised, 0.25 mm** proud of the ceiling (0.20–0.30 acceptable). Raised on the part = engraved into the mould core, which is the cheap, durable way to cut it; recessed on the part = raised on the core or on the silicone, which tears in pressure casting. For CNC metal the same artwork is engraved 0.2 mm instead; the silhouette is identical.
- **Minimum stroke 0.40 mm, minimum gap 0.40 mm, inner radii ≥ 0.15 mm, side draft 10–15°, flat top.** PolyJet holds 0.3 mm; silicone casting holds 0.4 mm reliably; injection holds 0.3 mm. Spec to the worst case.
- **Flat top, no texture.** Legibility underneath a cap is relief catching light, not contrast. Gloss helps: the raised plateau reads as a highlight edge.
- **Reads correctly when looking into the underside.** Say this explicitly to the toolmaker; mirrored chops are a classic mould mistake.
- **One orientation across all four caps.** Front pocket, bell toward the front wall.
- **Deliverables to the supplier:** the silhouette as a closed DXF/SVG at 1:1 with the envelope rectangle, the relief height, the min-feature table above, and a note that the mark may be dropped from a given process if it cannot hold 0.4 mm, rather than being coarsened.

### 3.3 Concept directions

Drawn to scale in [`brand-architecture/mark-concepts.png`](brand-architecture/mark-concepts.png) (SVG alongside).

**A. Stem and bell** — the thockophone reduced to two solid masses: a plus-shaped stem and a flared bell, joined by a short neck. Landscape lockup 5.5 × 2.6 mm for the redo envelope; radial "fan" variant 4.6 × 2.8 mm (stem toward the boss, bell toward the wall, matching the pocket's trapezoid) for the current geometry. No eyes, no housing. It keeps the one idea that is true of all three products: *the switch makes a sound*. Memphis caps sit on a stem; the mats draw the creature; SONA is literally a switch with a speaker. Risk (Codex's, and fair): without eyes and housing it must be checked that "plus + flare" still reads as a thing and not as a trumpet clip-art. The fix is proportion: a stubby, almost square bell and a plus whose arms are visibly the MX cross (1.35 : 1.20) rather than a symmetric cross.

**B. Chop** — a rounded-square cartouche (the keycap deck outline, also sona40's 20 mm corner language) around a plus stem. 3.2 × 3.2 mm. Safest to cast, most neutral, lowest regret. Weakness: it is one step from the generic "MX compatible" pictogram, and neutrality is not distinctiveness.

**C. Pie-cut pair** — two discs with wedge cuts: the house's eye grammar, nothing else. 3.4 × 1.4 mm. Under the cap, a hidden face looks up at the switch. This is the one that most literally embodies the design thread (a body that only shows itself to the person who lifts it), and it is charming. But pie-cut eyes are the shared grammar of the whole rubber-hose revival, the wedge is a 0.4 mm feature at the limit of casting, and it belongs to the mats' ink world more than to the House.

**D. Wobble plus** — the MX cross alone, drawn with the house's hand wobble. 2.6 × 2.6 mm. Honest and tiny, but a plus is medical, "add", Swiss; and the real cross is 3 mm away in the same cavity.

**E. Abstract asymmetric stamp** (Codex's counter-proposal, not sketched) — two unequal solid blocks sharing one diagonal cut; no enclosure, no counters. Owns nothing from any product, so it cannot be accused of letting the mats colonise Memphis. Its weakness is the same as its strength: it means nothing yet, and a solo maker has no advertising budget to teach it meaning.

### 3.4 Pick

**Superseded later on 2026-10-13: the eyes (C) go in this mould, flanking the stem (decision 7); B is the fallback.** Earlier the same day: **B, the chop, goes in this mould.** Jaime's reasoning: the character is still mats-adjacent and SONA has nothing visual decided; casting the character's silhouette now would commit the house to it before SONA has chosen. B is letterless and neutral, so it survives every answer to decision 1. Final artwork: 3.00 mm square, 0.45 mm ring, 0.65 / 0.20 mm corner radii, 1.30 × 0.45 mm plus, 0.40 mm gap; see [`brand-architecture/chop-B.svg`](brand-architecture/chop-B.svg), [`chop-B.dxf`](brand-architecture/chop-B.dxf), [`chop-B-sheet.png`](brand-architecture/chop-B-sheet.png) and the [tooling spec](brand-architecture/underside-mark-spec.md).

**A, stem and bell, becomes the pick if SONA adopts the character.** It would then be cut into a later tool (or the next revision of this one), not retrofitted. The original case for A is kept below because it is the case that will be re-argued at that point.

Original recommendation (before the decision): A, landscape version, with the fan as the fallback. Reasons, in order:

1. It is the only direction that is *derived from* the character family without *being* a character, which is exactly what a mark that must serve (a) and (b) needs. Promote it later and the eyes and housing come back; leave it as a chop and it is a quiet maker's stamp.
2. It encodes the one claim that is true of all three objects (the switch sings) rather than a claim that is true of one (the mats' cartoon world, or Memphis's palette).
3. It is castable: two masses, every stroke ≥ 0.4 mm, no counters.
4. Jaime already saw potential in this creature as a logo direction. This is the smallest commitment that keeps that door open; **it does not approve the thockophone as the logo.**

Do not pick D for any mould. C is evaluated properly in 3.5, because Jaime liked it.

### 3.5 The pie-cut eyes, evaluated (added 2026-10-13)

Jaime's reaction to the concept sheet: the two pie-cut eyes would be cute, "but then I guess the brand would have to lean over there maybe?" Yes, and that is the whole question. Taking it in two parts.

**Does it work physically?** Not as sketched; yes with changes. The 1.4 mm discs on the concept sheet have a wedge that narrows to zero at the centre, which is a cast-flash trap and below the 0.40 mm floor. Made honest: two **Ø2.0 mm** discs 0.8 mm apart, notch from 20° to 70°, mouth 0.85 mm, apex truncated at r = 0.5 so the inner edge is 0.42 mm. Total 4.8 × 2.0 mm; fits the 6 × 3 mm envelope with margin. Artwork: [`eyes-C.svg`](brand-architecture/eyes-C.svg), [`eyes-C.dxf`](brand-architecture/eyes-C.dxf), [`eyes-C-sheet.png`](brand-architecture/eyes-C-sheet.png); spec addendum in [`underside-mark-spec.md`](brand-architecture/underside-mark-spec.md) §9. Legibility caveat: in single-material relief there is no cream sclera and no ink outline, so each eye is a raised dot with a notch. Under raking light on gloss it reads as a face from 30 cm; on cobalt or black it reads as two dots until you know. The chop has the same problem and does not need to be read as anything, which is the honest difference.

**What does it commit the house to?** A character-led house. Two eyes on the underside of a Memphis cap say "there is a creature in here", and the house that signs that way has to keep creatures around: on the box, on the keyboard badge, on the site. That is a legitimate house (the mats already have the cast for it), but it is the one decision Jaime has explicitly left open (decision 1), and the eyes are the mats' facial grammar specifically, pie-cut pupils being the shared property of the whole rubber-hose revival besides. It also quietly settles what SONA's icon is before SONA has drawn anything.

**Honest take: stay neutral (B) for this mould.** The trade-off in one paragraph: the eyes are the more charming mark, they are the one direction that literally embodies the "body you only meet when you lift it" idea, and if the house ends up character-led they will look inevitable. Against that: they are a marginal cast where B is a safe one; they are the mats' grammar, not yet the house's; and they decide the open question by tooling rather than by design. The cost of B now is small and reversible (a chop can be replaced in the next tool, and Memphis caps will have more than one tool in their life); the cost of eyes now is a commitment made in the one place it cannot be edited. If SONA adopts the character, the next tool gets A or a face. One useful middle option for later, not now: the chop's rounded square with two pie-cut eyes inside instead of the plus, which is the house's keycap character reduced to a stamp; it would be the natural promotion of B once decision 1 is "character-led".

---

## 3b. Tone: playful character, rigorous craft (added 2026-10-13)

Jaime does not imagine the house being as serious as Rama Works, but he values Rama's commitment to very good design. The house tone, then: **playful in what it makes, serious in how it makes it.** The play lives in the objects and the characters; the seriousness lives in tolerances, finish, documentation and type. Never the reverse (serious objects with jokey branding is the failure mode of most "fun" hardware).

- **Type.** One quiet, well-set sans for everything written: badge, box, spec sheets, site, this memo. No display face, no hand-lettering in the identity; the mats' speech-bubble lettering stays inside the illustrations. The type is where the craft shows; the characters are where the play shows. They do not swap jobs.
- **Form.** Honest materials that look like what they are (molded plastic as plastic, cast resin as resin, as sona40 already says), generous radii, visible and deliberate part lines, dense in the hand. Precision is the premium signal across all three products, including the toy-register ones: a toy made to Naef tolerances is the house in one object.
- **Color.** A few saturated solids on a quiet ground, in every product. The palettes differ (Memphis, mats, SONA each have their own) and are not to be unified; what is shared is the restraint, not the swatches.
- **Character use.** Characters appear where the hand is not: packaging, mats, site, campaign video, instruction cards. They do not appear on the Memphis object, and on SONA only as a badge-sized icon if SONA adopts one. The house signature on objects is the chop, which is deliberately not a character. *(2026-10-13: this mould now carries the eyes instead, so the one character on the Memphis object is a hidden face you meet only when you lift the cap; see decision 7.)* If decision 1 lands on "character-led", the chop can be promoted to a face (3.5) and the rule above relaxes one notch, not more.
- **How Memphis coexists.** Memphis is the house's rigour shown as sculpture: no ink, no face, gloss, Memphis Milano palette. The house frames it (box, chop, shop page) and never decorates it. A customer should be able to buy the Memphis set and never meet a cartoon, and still feel the same hand that made the keyboard. That is the test of the tone: the seriousness must be legible on the product that has none of the play.
- **Voice in words.** Short, specific, factual, a little dry; the humour is in the objects. The existing repo READMEs are already close to this.

## 4. Recommendation, and the decisions only Jaime can make

### Recommendation

**Start endorsed (b), built to be promotable to a branded house (a).** Concretely:

- Put a letterless chop in the mould now, under the rules in 3.2 (decided: B). It is a maker's signature on day one; nothing else is decided by it.
- Run **one** naming exercise before the keyboard's interest check, with **two outputs**: a maker/house name and a keyboard model name. Launch the keyboard as "[Model], by [House]". Codex's warning is the right one: a campaign only builds umbrella equity if the campaign teaches the umbrella relationship. If the keyboard ships as "[Name]" alone, "[Name] Memphis" later sounds like a keyboard accessory.
- Keep Memphis visually sovereign: the House appears on the underside, the packaging and the shop, never on the cap's top surface, and Memphis's photography stays Memphis.
- Decide (a) vs (b) for real at the moment the campaign copy is written, not now. By then sona40's packaging will have shown whether the character family carries a product, and the chop will have been in hand for months.

Why not (a) now: there is no name, no clearance, and no public product; a branded house with an unknown name has nothing to lend. Why not (c): it throws away the only free marketing a solo maker has, which is that one audience (keyboard people who like playful objects) wants all three things.

### Decisions for Jaime (answered 2026-10-13; answers in bold at the top of each)

**1. Does the thockophone belong to the mats, or to the House?** → **Undecided; leans "SONA's icon" if SONA adopts it. Mould gets B.**
   - *House.* The stem-and-bell chop goes in the mould; the thockophone family becomes the house cast; SONA packaging gets a character. (Recommended, conditional on 3.3's proportion test.)
   - *Mats only.* The chop is **B** (rounded square + plus) or **E** (abstract stamp); the character family stays a Graph-Paper Universe asset; SONA finds its own mascot or none.
   - *Undecided.* Still pick B for the mould; it is the only direction that is neutral enough to survive either answer.

**2. Mould geometry: redo the ribs for the mark, or fit the mark to the ribs?** → **Redo: rib-free 6 × 3 mm front pocket.**
   - *Redo.* Reserve one rib-free front pocket, 6 × 3 mm envelope, landscape mark. Needs a CAD pass in `build_memphis.py` and the supplier's confirmation that three ribs suffice (or that their process does not need the ribs at all; many artisan casters use a solid roof and no ribs).
   - *Keep.* Fan variant, 4.6 × 2.8 mm, in the front pocket. No structural change; the mark is smaller and shallower-reading.
   - Either way: confirm with the supplier their minimum raised feature and whether they prefer raised or recessed; run the full-travel clearance check.

**3. Name the maker and the model separately, or let one word do both?** → **Two names; house of products on the Rama Works model, SONA a product under it.**
   - *Two names* ("[Model], by [House]"). One search, two clearances, roughly double the clearance cost (~$1–2K each per FOUNDATION §3.5). Keeps every architecture open. (Recommended.)
   - *One name* (the keyboard's name is the House). Cheaper and simpler, and it is exactly what (a) looks like, but it commits to (a) before the character family and the chop have been tested on a real product.

---

## 5. Name territory for an umbrella (later; directions only)

Flagged for after decision 3. Nothing here is a candidate; these are places to look. "Key Mats Universe" is descriptive and unownable and should stay a folder name.

- **The sound of the object.** Keyboard culture already has an onomatopoeia ("thock") that SONA turns literal. Coined two-syllable words built from that family of sounds, not the word itself (which is community slang and would read as appropriation of the hobby's vocabulary).
- **The small factory.** The toy-maker lineage sona40 cites: Naef, Brio, Kay Bojesen are maker names and workshop names. Territory: a short invented word that sounds like a mid-century workshop, with the chop as its stamp. This is the territory that fits "endorsed" best.
- **Spanish-rooted, Guadalajara-made.** A short Spanish or Spanish-sounding word with no English baggage, in the territory of workshop / play / small object. Advantage: ownable, honest about origin, pronounceable in English. Check it does not read as a different product category in Mexican Spanish.
- **The grid.** The graph paper under the mats as a place, not a material: a coined place-name where the characters live. Fits (a) more than (b), because it names a world rather than a maker.
- **The character's own name.** Give the thockophone a proper name and let the House borrow it. Highest charm, highest risk: it hard-commits decision 1 to "House" and makes Memphis live under a cartoon's name.

Rule for all five: two syllables, class 9 and class 15 clearance before any public use, a sane .com, and it must sit comfortably in the sentence "Memphis, by ____" as well as on a keyboard badge.

---

## Appendix: external stress test

One Codex consult (high reasoning) was run against the draft recommendation. Its four points, and where they landed:

1. *"You're adding a brand before there's anything for it to endorse."* Accepted as the reason not to go (a) now; the chop is framed as a signature, not a logo.
2. *"The thockophone gives one product's universe ownership of the others."* Accepted as decision 1; the pick stays A only on the condition that it is reduced to the switch-sings idea and tested without eyes.
3. *"The pocket is moving mechanical clearance."* Accepted; clearance check added to 3.1, with the rib-height argument for why it is very likely fine.
4. *"Name the maker and the model separately."* Accepted as decision 3 and the "[Model], by [House]" rule.

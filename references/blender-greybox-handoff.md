# 3D / Blender Greybox Handoff Checklist (Zero-3D-Flavor Standard)

> **Core Division of Labor**: 3D greyboxes (Blender / Three.js / SketchUp) are unbeatable for **hard-surface architecture, exact 2:1 isometric sightlines, and walkable floor layout** — NOT for organic foliage silhouettes or hand-pixeled surface texture. Follow these 6 rules when exporting greyboxes so the `5.25×` Domino reforge hits studio quality on the first pass.

---

## 1. Ban Large Blank Modern Walls & Smooth Flat Cutaway Caps
- **Avoid**: Blank smooth wall spans wider than `40px` (~1.5–2m) or razor-flat modern plaster cutaway wall tops.
- **Do instead**:
  - **Cutaway Wall Caps**: Model stepped chiseled masonry capstones or chunky dark-outlined timber top beams with corner posts.
  - **Break Up Wall Spans**: Add vertical timber pilasters, recessed arched alcoves, built-in wall shelving, brick archways, mullioned windows, and dark wood wainscoting/baseboards.
  - **Chimneys / Fireplaces / Counters**: Avoid bare rectangular boxes — add stepped moldings, corbels, flue pipes, or hanging racks.

## 2. Enforce Anti-Shoebox Architecture
- **Non-Rectangular Footprints**: L-shapes, stepped setbacks, semi-circular bays, 45° chamfered corners, or protruding glass conservatories.
- **3+ Wall Heights**: Low foreground cutaway piers + mid-height dividers/arches + taller back walls or split-level mezzanines.
- **Multi-Level Elevation**: 2–3 wide wood/stone steps separating functional zones (e.g., main hall → sunken lounge or raised bakery loft).
- **Interior Fill Ratio**: Cutaway interior floors occupy `80%–85%` of the frame, leaving a clean `15%–20%` exterior continuity strip along the bottom edge.

## 3. Organic Foliage — Model ONLY the Pot / Trunk Base!
- **Avoid**: Low-poly `Icosphere` tree canopies, rigid geometric cone bushes, or smooth hemispherical flower domes (locking `(+0, +0)` onto them produces plastic-looking "pixel polyhedrons").
- **Do instead**:
  - **Trees**: Place only the **tree pit + trunk/main fork footprint** (leave canopy empty or use a faint guide ring).
  - **Potted Plants & Window Boxes**: Model crisp terracotta pots and wooden planter boxes accurately, leaving foliage minimal so NB3 can unbind silhouettes into airy, overhanging hand-pixeled leaf clusters and trailing vines!

## 4. Ban `Alt+D` Cloned Prop Rows
- **Avoid**: 6 identical white circular tables with identical centered flowerpots in a straight row, or 16 identical round loaves filling 4 shelves, or 3 identical placeholder wall frames.
- **Do instead**:
  - Mix round/square/cloth-draped tables, jitter chair yaw by `±10°–20°`, and vary placeholder prop volumes (open book, tray, carafe, vase).
  - Leave `15%–20%` breathing room on shelves and mix silhouettes (baskets, jars, bottles, draped cloth).
  - For framed art/chalkboards, model only the outer frame volume (zero repetitive dot placeholders).

## 5. Grounded Base Value Hierarchy & Directional Sun
- **Grounded Wood & Dark Anchors**: Keep wood floors rich caramel-walnut rather than pale peach/white, balanced with dark anchors (heritage teal, walnut, indigo-slate iron) so warm lamps and characters pop.
- **Directional Daylight + Cool Shadows**: Upper-left low-angle sunlight (`30°–38°`) casting crisp diagonal cool lavender-indigo shadows (never flat ambient lighting).
- **Clear Glass Frames**: Model crisp muntins/frames without milky translucent fog planes that blur plants or pastries behind the glass.

## 6. Orthographic Camera & Character Scale Specs
- **Camera**: Pure `2:1` Orthographic Pixel Isometric (`Pitch = 30.0°`, `Yaw = ±45°`), crisp PNG export (`1920×1080` or `1344×756`, zero perspective distortion).
- **Character Scale Lock (`32.0 ortho-px/m` for `64×64` / ~`57px` HD sprites, or `33–36px` for compact `640×360` scenes)**:
  - Door height `≥ 1.1×–1.25×` character height;
  - Counter height ≈ character waist/chest; chair seat ≈ character knee;
  - Main walkways `≥ 55px` clear (~1.5× character width); secondary aisles `≥ 36px` clear.
- **Zero characters, zero UI, zero readable text**.

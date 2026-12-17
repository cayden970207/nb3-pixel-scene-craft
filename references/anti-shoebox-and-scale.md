# Anti-Shoebox Architectural Rules, World Scale Spec & 3D Greybox Intake

## 1. World Scale Specification (Constant Character Scale + RPG "TARDIS" Interior Rule)

Never scale furniture or characters up/down to fill a canvas. Keep character height constant across your entire game world, and scale the **room/map footprint** by scene tier:

| Tier | Scene Type | Logical Canvas | Player Height | Interior / Exterior Split | Min Walkable Clearance | Domino Grid |
|---|---|---|---|---|---|---|
| **Tier S** | Single-Screen Street Exterior | `640×360` | `32–35px` | Architecture 55% + Street/Relief/Flora 45% | Sidewalk `≥ 55px` | 9 tiles (`3×3`) |
| **Tier M** | Spacious Shop Interior (Single-Screen) | `640×360` | `33–36px` | **Interior Floor 80%–85%** + Bottom Exterior Strip 15% | Main Hall `≥ 55px` / Aisles `≥ 36px` | 9 tiles (`3×3`) |
| **Tier L** | Large Hub / Shop (`58px` HD `studio_64` chars) | `960×540` or `1280×720` | `56–59px` (`32 ortho-px/m`) | Interior 85%–90% (multi-zone + split-level) | Main Hall `≥ 70px` | 12–24 overlapping `256×144` tiles |
| **Tier XL** | Continuous High-Street District | Modular `1280×720` or `1024×640` blocks | Constant (`32 ortho-px/m`) | Continuous multi-building blocks + plazas/bridges | Sidewalk `≥ 60px` | Chained from shared Master Swatch |

---

## 2. The 5 Anti-Shoebox Architectural Rules (Solve Flatness in 3D FIRST!)

Before spending NB3 generations on a greybox (from Blender, Three.js, SketchUp, or CAD), audit it against these 5 rules:

1. **Non-Rectangular Footprint (Break the Box)**
   - Never use a 4-wall parallel rectangle. Include at least **1 outward projection** (octagonal bay window, projecting pillared porch, glass conservatory) AND **1 inward recession/step-in** (recessed doorway porch, pocket courtyard garden, L-shaped wing).
2. **At Least 3 Distinct Wall Heights (Multi-Height Silhouette)**
   - *Interiors*: Stepped back walls (e.g., taller brick chimney breast rising above main wall) + mid-ground half-wall bookcase/planter divider or timber archway + stepped foreground cutaway piers (higher at corners/pilasters, dipping down at window sills — never sliced flat at one height!).
   - *Exteriors*: Stepped rooflines/dormers/chimneys + mid-height bay projections/balconies + low stone garden walls/cast-iron railings. Avoid massive blank flat roofs occupying corners.
3. **2–3 True Floor / Terrain Elevations (Verticality)**
   - *Interiors*: Main lower floor + raised split-level mezzanine (`+14–18px` via 3–4 wide steps) or sunken reading/lounge pit.
   - *Exteriors*: Sunken basement area with cast-iron railings + 4–5 stone entrance steps, sloped/stepped street corners, or canal bridge elevation drop.
4. **Real 3D Wall Relief (Never Flat Wallpaper)**
   - Deeply recessed window reveals, protruding stone pilasters, protruding brick chimney breasts, bookshelves/fireplaces recessed INTO thick masonry walls, overhanging cornices and lintels.
5. **At Least One 45° Chamfer, Octagon, or Arch (Organic Break)**
   - Octagonal 45° bay window, 45° chamfered bar/counter corner, arched window headers, arched timber portal, or curved stone planter/bridge. Breaking 100% 90° orthogonality eliminates CAD rigidity instantly.

---

## 3. Lighting & Anti-Flat Contrast Rules (For 3D Greybox Exports)

- **Sun Direction**: Upper-left directional daylight with a **low-to-medium elevation (`~30°–38°`)** — high top-down sun shrinks shadows and makes wide shots look flat! Lower sun casts bold diagonal shadows across streets, alleys, and interior floorboards.
- **Hue-Shifted Lighting (No Muddy Grey/Black AO)**:
  - Sunlit planes: warm golden-cream tint.
  - Shaded walls & cast ground shadows: cool **lavender-periwinkle / indigo-plum** tint (1.5–2 value steps darker than sunlit planes so 3D volume pops at thumbnail zoom).
- **Grounded Value Anchors**: Balance bright cream moldings/flagstones with rich dark anchors (deep heritage teal, dark caramel walnut, deep indigo-slate iron, warm terracotta-sienna brick) so warm brass lamps and sunlit highlights genuinely glow.

---

## 4. 3D Greybox Intake Checklist

When receiving a greybox image from Blender / Three.js / SketchUp:
1. **Verify Projection & Crop**: Check that verticals are strictly vertical (orthographic, zero perspective convergence) and diagonals match `~2:1` isometric. Normalize to `1344×756` (`16:9`) without stretching (letterbox/crop cleanly if needed, preserving exact `2:1` angle).
2. **Verify Exterior ↔ Interior Continuity** (if paired with an existing scene): Check doorway side, step count, bay window position, mullion rhythm, exterior siding color, and street/garden edge cues.
3. **Check Playable Space & Sightlines**: Confirm no foreground wall, pillar, or mid-ground arch blocks critical focal props or narrows walking routes below `36px`.
4. **Decide Stage 1 Entry Path**:
   - *Raw clay/grey or dull-colored 3D render* → Run **Stage 1 Storybook Color Blockout Pass** + 50% overlay alignment check first!
   - *Already color-blocked with clear hue-shifted lighting & dark anchors* → Go straight to **Stage 2 (`C0` Master Swatch)**!
5. **Lock 3 Checkpoints**: Record 3 fixed logical `(x, y, w, h)` boxes in `checkpoints.json` before starting Stage 2.

# V6.2 Studio Production Gates & Multi-Zone Architecture

These six battle-tested production upgrades were forged on real `1280×720` and multi-zone `2368×720` coastal town maps (`32.0 ortho-px/m`) and eliminate the subtle failure modes that appear once you move beyond single-screen prototypes.

---

## 0. Start Small First — The Recommended Scale Ladder

**Always guide users to start on a small map first (`640×360`, 9 tiles) before scaling up to a city block or multi-zone world!**

| Stage | Logical Size | Tile Count (`256×144`) | Recommended Use | Wall-Clock (NB3) |
| :--- | :---: | :---: | :--- | :---: |
| **Tier 1 — Starter Prototype *(Start Here!)*** | `640×360` | **`9` tiles (`3×3`)** | First test of a new art style, single shopfront corner, cozy interior, or courtyard. Fast `C0` style lock, fast iteration, low cost. | ~3–5 min |
| **Tier 2 — Neighborhood Block** | `960×540` | `24` tiles (`4×6`) | Single street segment or multi-room hub once Tier 1 proves your palette, `1px` ink weight, and ground albedo. | ~8–12 min |
| **Tier 3 — Full City Street** | `1280×720` | `42` tiles (`6×7`) | Full walkable district with multiple storefronts, vehicles, plazas, and water fronts (best painted via **4-Lane Even/Odd Wavefront**). | ~6–8 min (4 lanes) |
| **Tier 4 — Multi-Zone Seamless World** | `N × 1280×720` (`192×720` overlap) | `42` tiles / zone | Connected walkable city streets where Zone `K+1`'s leftmost `192×720` is pixel-locked `0.000 px` to Zone `K`'s frozen rightmost `192×720`. | ~6–8 min / zone |

> **Why Start Small?** Every architectural habit — camera pitch, `1px #241d22` outline weight, cool-grey ground albedo, empty tree pits, and 1:1 character scale — can be proven in **9 tiles (`640×360`)** in under 5 minutes. Only expand to `960×540` or `1280×720` after your `640×360` prototype passes `audit_map_completeness.py` and looks crisp at `300%` zoom.

---

## 1. Pure-Python V6.2 Domino, Seam-Bridge & Lock Toolchain

In addition to the legacy Node.js/ImageMagick scripts, `scripts/` now ships a zero-ImageMagick **Pure-Python (`Pillow + NumPy + SciPy`)** production toolchain:

| Script | Role | Key Commands / Guarantees |
| :--- | :--- | :--- |
| `scripts/domino_v52.py` | Full V5.2/V6.2 Domino engine | `init`, `guide`, `commit --max-shift 3`, `restitch --margin 12` (DP minimum-energy seams), `scan-seams`, `bridge-guide`, `bridge-apply`, `lock-master --chmod-readonly` |
| `scripts/atomic_domino.py` | Race-free parallel wrapper | Wraps `domino_v52.py` with `fcntl.flock` on `<work_dir>/.domino.lock` so 2–4 agents commit concurrently with zero corruption |
| `scripts/audit_map_completeness.py` | Mandatory Post-Assembly Global Gate | Checks `pure_black == 0`, global horizontal seams, sunlit stone chromatic uniformity (`R-B <= 18`, `Δ(R-B) <= 15`), and 3D ghost-remnant / missing-prop overlay |
| `scripts/qa_scene_audit.py` | Pixel forensics & cluster QA | Verifies `intra_cell_MAD < 1.5`, palette compactness, outline contrast, and zero soft-blur drift |
| `scripts/water_25d_utils.py` | Water underbed & 2.5D helpers | Generates `WaterUnderbed` strictly inside `06_water_map.R > 0` (`dry_diff == 0`) |
| `scripts/threejs_7pass_template.html` | Zero-Blender Three.js 7-pass exporter | Renders exact `30°` 2:1 orthographic `01_color`, `02_hard_mask`, `05_depth16` (`uint16`), `05_walk_nav`, `06_water_map`, and `06_scene_meta.json` |

**Critical `commit` & `bridge-apply` Rules**:
- Always pass **`--max-shift 3`** on `domino_v52.py commit` (never loose `--max-shift 12`, which can lock onto repeating bricks one row off).
- Always store **tile-local** coordinates `[gx0, gy0, gx1, gy1]` inside `bridge_meta.json`'s `patch_roi` (not global canvas coordinates) before running `domino_v52.py bridge-apply`.
- Always verify `shift == (+0, +0)`, `pure_black == 0`, `intra_cell_MAD < 1.5`, and `overlap_MAE < 12` on every tile commit.

---

## 2. Route A No-Tree 3D Greybox + 1:1 2.5D Asset-Bible Tree Sprites

**Hard Lesson Learned**: Feeding smooth 3D geometric tree spheres/blobs (or faceted low-poly rooftop shrubs) into NB3 causes the model to drift into soft, painterly, Ghibli-style foliage that clashes violently with crisp `1px`-outlined Chucklefish/Witchbrook pixel architecture — AND causes tree style inconsistency across tiles and streets!

**The V6.2 Route A Solution**:
1. **Keep Street Trees OUT of the 3D Greybox (`canopy_px == 0`)**:
   - In your 3D scene (`world.mjs` / Blender), keep ONLY **clean circular stone-rimmed brown soil planter pits** + trunk collision cylinders at each tree's `(x, z)` anchor (exported in `06_scene_meta.json -> trees[]`).
   - Also keep rooftop gardens free of giant faceted 3D polygon blobs — place clean low terracotta planters so NB3 paints delicate low herbs/flowers.
2. **Enforce Empty Tree Pits in Every Domino Prompt**:
   - Explicitly instruct NB3: *"Keep circular stone tree pits 100% EMPTY (clean brown soil inside carved limestone rim — ZERO trees, ZERO bushes, ZERO trunks painted on the pit!)."*
3. **Composite / Render Real 1:1 Hand-Pixeled 2.5D Tree Sprites**:
   - Forge a small reusable library of crisp `1:1` pixel-art trees (with `#19321f` dark-forest `1px` outlines and 4-band flat emerald leaf clusters) and Y-sort them directly at each tree's exact projected `(px, py)` pit coordinate at runtime (and in final showcase renders), with automatic **`2×2` Bayer X-Ray occlusion** when characters walk behind canopies!

---

## 3. Mandatory Pre-Paint 3D Structural Audit Gate

**Never paint a single Domino tile on a newly built 3D greybox until it passes a Read-Only Structural Audit!** NB3 is ruthlessly faithful to 3D geometry — if a 3D wall clips a window, an AC unit covers shutters, a hanging sign intersects a streetlamp, or a vertical river bank is mistakenly flagged walkable, NB3 will faithfully immortalize every defect across 42 tiles.

**Pre-Paint 3D Audit Checklist (Run Read-Only First!)**:
1. **Render a 6-Panel `200%` Nearest-Neighbor Zoom Contact Sheet** covering the entire canvas (marking any cross-zone locked overlap line in red, e.g., `x = 192`).
2. **Inspect Every Building Junction & Prop Cluster** (both visually and via 3D bounding-box intersection checks):
   - AC condenser units clipping into windows, shutters, or archways;
   - Hanging signs colliding with streetlamps, vending machines, or awnings;
   - Adjacent corner balconies or flowerboxes kissing/interpenetrating;
   - Overhanging neighboring roof eaves penetrating taller walls;
   - Half-sliced windows or doors trapped behind narrow building corners;
   - Bike racks, benches, or stalls clipping wall bases;
   - Floating ropes, antennas, dormer gaps, skylights mismatched to roof slope, or bottom-edge vehicles/boats getting sliced off.
3. **Audit Walkability & Navigation Maps (`05_walk_nav.png`)**:
   - Verify **zero vertical retaining walls / canal banks** are mistakenly tagged with walkable stone `surface_id = 200` (exclude vertical faces while preserving stair top-landing transitions so all `walk_zones` and `interacts` remain reachable).
4. **Preserve Global Seeded `rand()` Order on Multi-Zone Worlds**:
   - When fixing Zone `K+1` in a shared 3D script (`world.mjs`), **never** delete randomized sub-generators (`planter()`, `brickwork()`, `vine()`) in a way that shifts subsequent `rand()` calls — preserve exact RNG consumption order (or filter meshes post-generation) and assert **`0 px` diff across all 5 exported maps of Zone `K`**!

---

## 4. Neutral Cool-Grey Ground Albedo & Anti-Domino Chromatic Drift

**Game-Engine Albedo Principle**: Never bake sunset orange, amber, or golden-hour warmth directly into walkable sidewalk/plaza stone textures!
- If stone pavers are painted in **crisp, neutral cool-grey architectural limestone albedo** (`RGB ≈ [178, 175, 170]` in sunlight, `R - B ≈ 5–12`; cool slate `[128, 132, 141]` in shadow):
  1. Colorful storefronts, awnings, vehicles, trees, and 1:1 RPG characters pop crisply against neutral ground;
  2. Real-time engine shaders / LUTs can cleanly drive **Morning, Noon, Golden Hour Sunset, Twilight, and Rain** without blowing out orange pavers into neon cheddar!
- **Prevent Domino Cumulative Chromatic Drift**:
  - **BANNED prompt words for stone ground**: NEVER write `"warm honey"`, `"golden"`, `"amber"`, `"warm sunlit beige"`, or `"ochre stone"` in chained Domino prompts! A tiny `+10` warm shift on tile 1 compounds across 3–4 hops into `R - B = 90+` orange cliffs along tile borders.
  - **REQUIRED prompt wording**: Always write `"crisp cool-neutral grey architectural limestone pavers matching the locked border (RGB ~178,175,170, cool-slate cast shadows, ZERO warm yellow/amber/orange drift!)"`.
  - **Use a Cool-Grey Road Craft Twin**: Crop your Image 2 road/plaza reference strictly from an already-verified cool-grey ground swatch (`R - B <= 12`).
  - **Quantitative Gate**: Enforce **`max_region_rb <= 18.0`** and **`delta_rb <= 15.0`** via `scripts/audit_map_completeness.py`. If an earlier tile wave drifted warm, normalize ONLY ground stone pixels (`nav[:,:,2] == 200 & D == 0 & sat3d <= 32`) while keeping high-frequency brick texture intact and leaving all foreground props/buildings `100%` untouched.

---

## 5. Mandatory Post-Assembly Full-Map Audit & V5.2 Surgical Patching

**Rule**: Every time a full map finishes **OR** any subset of tiles is unlocked and repainted, you MUST run the full **3-Part Post-Assembly Audit** before showing or locking the master:

```bash
python3 <SKILL_DIR>/scripts/audit_map_completeness.py \
  --master ./pixel_scenes/<scene>/Master.png \
  --maps-dir ./pixel_scenes/<scene>/maps \
  --out-dir ./pixel_scenes/<scene>/audit_report \
  --max-rb 18.0 --max-delta-rb 15.0
```

1. **Full-Map Seam Heatmap**: Confirms zero global horizontal tile cliffs (`global_horizontal_seams == []`) and flags vertical seam anomalies; run `domino_v52.py restitch --margin 12` followed by `bridge-guide` / `bridge-apply` on any surviving junction.
2. **3D-vs-Master Completeness Check (Missing-Prop & Ghost-Remnant Detector)**: Automatically catches two notorious partial-edit bugs:
   - *Missing new props* whose bounding box spilled into an unlocked neighbor's overlap (e.g., a newly separated bus stop signpost swallowed by an old locked tile);
   - *Ghost remnants of deleted props* protruding from an old locked neighbor (e.g., half a deleted bench or old roof slab!).
3. **V5.2 1:1 Surgical Micro-Patch (`200×200 → 1000×1000`)**:
   - For isolated micro-fixes (weird signboard, door refinement, half-clipped alley window, replacing awkward ledge flowerpots with climbing ivy/rose vines), crop a tight `200×200` logical context window around the defect, upscale `5×` nearest-neighbor to `1000×1000`, edit in `1:1` aspect ratio via NB3 (keeping the outer frame 100% locked), median-extract back to `200×200`, verify `shift == (+0, +0)` and `outer_MAE < 2.0`, and splice strictly inside the interior ROI!
4. **Freeze Read-Only Master**: Lock every signed-off master with `domino_v52.py lock-master --master <png> --out-json <lock.json> --chmod-readonly`.

---

## 6. Multi-Zone Shared Corridors, 4-Lane Even/Odd Wavefront, `30°` Camera & `uint16` Depth16

1. **Exact `30.0°` 2:1 Isometric Orthographic Camera**:
   - Use **`Azimuth = 45.0°`, `Elevation = 30.0°`** (`sin 30° = 0.500000`, guaranteeing exact `2:1` pixel projection ratio — NOT `35.264°`!).
   - Verify `iso_2to1_ratio == 2.0` and `ortho_error_px == 0.0`.
2. **Overflow-Safe `uint16` `05_depth16.png` Encoding**:
   - Encode pixel depth `D` across `R` and `B` channels: **`D = R * 256 + B`** (supports up to `65,535 px` without clipping tall multi-story towers — never old 8-bit `R * 2 + parity`!).
   - Encode canopy / overhang X-Ray mask in `G`: **`G == 128`** triggers `2×2` Bayer X-Ray transparency when the player walks behind; **`G == 0`** = solid occlusion.
3. **Pixel-Locked Cross-Zone Corridor (`192×720`, `0.000 px` Drift)**:
   - Render all connected zones from ONE unified 3D Master world (`2368×720` = two `1280×720` zones sharing an exact `192×720` overlap strip where Zone 1 `x=1088..1279` == Zone 2 `x=0..191`).
   - Once Zone 1 Master is frozen Read-Only, copy `Zone1[:, 1088:1280]` verbatim into `Zone2/working_canvas.png[:, 0:192]` and set `Zone2/locked_mask.png[:, 0:192] = 255` before painting Zone 2. Every `col 0` tile of Zone 2 seamlessly grows out of Zone 1's exact pixels!
4. **4-Lane Even/Odd Wavefront Parallelism (Zero Overlap, ~3–4× Faster!)**:
   - On a `6×7` (`42`-tile, `1280×720`) grid with `256×144` tiles stepped by `oy = 0, 96, 192, 288, 384, 480, 576`:
     - **Wave 1 (4 parallel workers, `48px` vertical gaps = `0` overlap)**: Paint all 4 Even Rows simultaneously left-to-right (`R0 y=0..144`, `R2 y=192..336`, `R4 y=384..528`, `R6 y=576..720` — `24` tiles total!).
     - **Wave 2 (3 parallel workers, `48px` vertical gaps + BOTH top & bottom already locked!)**: Paint all 3 Odd Rows left-to-right (`R1 y=96..240`, `R3 y=288..432`, `R5 y=480..624` — `18` tiles total!), while Worker 4 stands by for instant Seam-Bridges!
   - All `guide` and `commit` calls route through `scripts/atomic_domino.py` (`fcntl.flock`) so concurrent writes never collide.

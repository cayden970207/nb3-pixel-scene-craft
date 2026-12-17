---
name: nb3-pixel-scene-craft
description: >-
  End-to-end production pipeline for creating, reskinning, or upgrading studio-grade
  2:1 isometric pixel-art game environments (640x360 single-screen or 960x540 /
  1280x720 multi-screen @ 32 ortho-px/m) with Nano Banana 3 (NB3). Supports 3
  clean modes: (A) 3D Greybox (Blender / Three.js / SketchUp) to crisp 5.25x
  hand-pixeled art, (B) Pure-2D worldview reskinning & interior shells via 3x3
  overlapping 5.25x Domino Reforge, and (C) Zero-Re-Feed non-destructive 5.25x
  furniture/prop replacement via binary-alpha lossless patch layers. Delivers
  zero 2.1x pixel soup, zero shift (+0, +0), zero visible tile seams, and true
  1px structural ink parity with 1:1 RPG character sprites.
---

# Nano Banana 3 Pixel Scene Craft (`nb3-pixel-scene-craft`)

**Forge razor-sharp `2:1` isometric pixel-art game scenes (`640×360` single-screen or `960×540` / `1280×720` multi-screen) with ZERO `2.1×` pixel soup, ZERO `(+0, +0)` shift, ZERO visible tile seams, and true `1px` espresso-plum structural ink parity with 1:1 RPG character sprites.**

Part of the **Pixel Barista** game-craft suite — pairs directly with `nb3-pixel-character-craft` (1:1 pixel characters) and `pixel-water-and-25d-layers` (stepped pixel water, walkability & 2.5D depth occlusion).

---

## 0. Mandatory Agent Protocol & Mode Routing

Before generating any tiles, confirm the user's entry path and workspace:

1. **Choose the Exact Mode (Never Mix Conflicting Pipelines!)**:
   - **Mode A — 3D Greybox → `5.25×` Pixel Scene *(Recommended for New Worlds & Multi-Screen Hubs)***: You have (or will render) a `2:1` orthographic 3D greybox from Blender, Three.js, SketchUp, or CAD. Uses `scripts/domino_pixel_pipeline.mjs` (Node.js + ImageMagick `magick`).
   - **Mode B — Pure-2D `5.25×` Domino Reforge / Worldview Reskin *(Zero 3D Needed)***: You want to transform or rebuild a `640×360` 2:1 isometric 2D layout into an original worldview (e.g., Eastern Xianxia, fantasy town, cozy interior) using `3×3` chain-locked `256×144` tiles. Uses `scripts/domino_tile_tools.py` (Python + ImageMagick `magick`).
   - **Mode C — Zero-Re-Feed Non-Destructive Prop & Furniture Replacement**: You already have a finished master map and want to upgrade/swap furniture or fix local details without ever re-feeding or blurring the master. Outputs tight binary-alpha lossless patch PNGs (`alpha ∈ {0, 255}`, `MAE = 0.000000`) indexed in `manifest.json`.
2. **Strict Workspace Isolation**: **NEVER write project assets into `<SKILL_DIR>`!** Create a clean working folder inside the user's current workspace (e.g., `./pixel_scenes/<scene_id>/`) and only **read** `scripts/` and `references/` from `<SKILL_DIR>`.
3. **Mandatory Pilot Gate (Anti-Waste Brake)**: Always verify the **`C0` Master Style Swatch (`256×144` → `5.25×`)** with the user BEFORE batch-generating the remaining Domino tiles!
4. **Dual-Channel NB3 Execution (Works Everywhere!)**:
   - **Channel 1 (Automatic — Built-in Image Tool or API)**: Invoke Nano Banana 3 directly (`16:9`, `1344×756` or `2K`). Strictly **1 concurrent generation** at a time; at most **1 retry after 15s** on HTTP 503; never retry HTTP 429 quota exhaustion. Optional async runner: `scripts/toapis_nb3.py` when `TOAPIS_API_KEY` is provided in the user's environment.
   - **Channel 2 (Zero-API Web Relay — Claude Code / Cursor / Gemini / AI Studio / Flow)**: Build the exact `1344×756` guide PNG(s), print their local file paths plus the ready-to-copy prompt, tell the user where to save the generated `16:9` output inside `./pixel_scenes/<scene_id>/raw/`, and run extraction, shift measurement, and compositing automatically once saved.

---

## 1. Non-Negotiable Pixel-Craft Guardrails

- **Zero `2.1×` Pixels in Final Output**: Single-shot `1344×756 → 640×360` (`2.1×`) is ONLY for Stage 1 layout/color blockout. `100%` of the final canvas MUST be forged at **`5.25×` (`256×144` logical tile → `1344×756`)**.
- **Unified `1px` Dark Espresso-Plum Structural Ink (`#2a1b24` / `#2b171b`)**: Every architectural edge, cutaway stone block, pillar, counter rim, hanging lamp, display case, chair, and pot shares crisp `1px` dark structural outlines (so `1:1` outlined RPG characters sit naturally inside the world), while walkable flagstones, wood floorboards, and rugs stay soft and outline-free.
- **Hard 3–4 Tone Pixel Clusters (Zero 24-Bit Gradients or Milky Glass)**: Shade brick, stone, wood, brass, and foliage in 3–4 crisp stepped color clusters. Use wide clean wood panels instead of tight `1px` pinstripes (which `Box`-downsample into muddy brown), and crystal-clear `1px` glass rims instead of foggy translucent haze.
- **Hard Surface Lock vs. Organic Foliage Unbinding**: Lock `(+0, +0)` strictly on hard architecture (walls, arches, stairs, counters, doors, pots/planter bases), and **UNLOCK silhouettes on organic foliage** (trees, bushes, hanging vines, window boxes) so rigid 3D spheres/cones become airy, overhanging hand-pixeled leaf clusters.
- **Hybrid vs. Pure `5.25× Point` Guide Hygiene**:
  - *Full-scene Domino Reforge*: `-filter Point` on already-finished `5.25×` overlap strips + `-filter Mitchell` smooth on unfinished architectural shells (never `Point`-upscale unfinished `2.1×` crust).
  - *Local Prop/Furniture Reforge (Mode C)*: Quantize & composite the `32.0 ortho-px/m` prop guide cleanly at `256×144` FIRST, then upscale the ENTIRE `256×144` guide with `-filter Point` to `1344×756` (prevents NB3 from slipping into `2.6×` sub-pixels that `Box`-downsample into milky fog).
- **Zero People / Zero UI / Zero Readable Text** in base environment maps unless explicitly requested.
- **Image Tooling Hygiene**: Use ImageMagick (`magick`) + Node.js / Python raw RGB piping — never assume PIL/FreeType (`-annotate`). Build comparison spacers with `-size WxH xc:#141a23` (never `-splice`), and always guard `0 <= rx < W` and `0 <= ry < H` when compositing.

---

## 2. Mode A — 3D Greybox → `5.25×` Pixel Scene (4-Stage SOP)

Best for **new worlds, interiors, and multi-screen maps (`640×360`, `960×540`, `1280×720` @ `32.0 ortho-px/m`)**.

### Stage 0 — Greybox Intake, Scale & Anti-Shoebox Audit
1. Before rendering or pixelating a 3D greybox, review [blender-greybox-handoff.md](./references/blender-greybox-handoff.md) and [anti-shoebox-and-scale.md](./references/anti-shoebox-and-scale.md):
   - Break flat shoeboxes in 3D first: non-rectangular footprint, 3+ wall heights, stepped cutaway wall caps, recessed alcoves/windows, low-angle directional sun (`30°–38°`), and zero cloned table/shelf rows.
   - Keep `2:1` orthographic projection (`Azim = 45°`, `Elev = 30.0°`, zero perspective convergence).
   - Lock consistent world scale (`32.0 ortho-px/m` for `56–59px` `studio_64` characters, or `32–36px` player height on compact `640×360` scenes; main routes `≥ 55px` clear, secondary aisles `≥ 36px` clear).
2. Normalize the greybox to exact `16:9` (`1344×756` for `640×360` scenes) and lock **3 Fixed Inspection Checkpoints** (`checkpoints.json`) upfront.

### Stage 1 — Hue-Shifted Storybook Color Blockout (Anti-AI-Color Gate)
- If your 3D render already has grounded storybook colors, warm sunlit planes, and cool lavender-indigo shadows, skip straight to Stage 2.
- If it is raw neutral clay/grey, run **Template 1** in [mode-greybox-prompts.md](./references/mode-greybox-prompts.md) and verify alignment via a 50% blend overlay (`magick greybox.png color_blockout.png -compose blend -define compose:args=50 -composite overlay_check.png`).

### Stage 2 — `256×144` (`5.25×`) Original Master Style Swatch (`C0`)
1. Initialize the Domino workspace:
   ```bash
   node <SKILL_DIR>/scripts/domino_pixel_pipeline.mjs init \
     --guide ./pixel_scenes/<scene>/color_blockout.png \
     --out ./pixel_scenes/<scene>/work_domino
   ```
2. Build the center multi-material hero crop `C0 (192, 108)` covering 5+ materials (masonry, wood, glass, foliage, paving, props):
   ```bash
   node <SKILL_DIR>/scripts/domino_pixel_pipeline.mjs guide C0 --out ./pixel_scenes/<scene>/work_domino
   ```
3. Generate `C0` at `5.25×` (`1344×756` or `2K`) with **Template 2** in [mode-greybox-prompts.md](./references/mode-greybox-prompts.md):
   - *First scene in a brand-new world*: pair `guide_C0` (Image 1) with a `5.25× Point` hand-pixeled craft swatch (Image 2, strictly for 1px ink & cluster brushwork — zero geometry copied).
   - *All subsequent tiles, scenes & interiors*: use **ONLY your project's own locked `master_swatch_5.25x_point.png`** as Image 2!
4. Inspect `C0` at `300%` with the user (Pilot Gate!), then commit:
   ```bash
   node <SKILL_DIR>/scripts/domino_pixel_pipeline.mjs commit C0 <raw_c0.png> --out ./pixel_scenes/<scene>/work_domino
   ```

### Stage 3 — Overlapping Hybrid Domino Reforge (`T1`–`T8` or Multi-Screen Grid)
Radiate outward from `C0 (192, 108)` in anchor-locked order (`T1_CT → T2_CB → T3_RM → T4_RT → T5_RB → T6_LM → T7_LT → T8_LB` for `640×360`; or chained overlapping `256×144` tiles for `960×540` / `1280×720`):
1. Build Hybrid Domino Guide: `node <SKILL_DIR>/scripts/domino_pixel_pipeline.mjs guide <TILE> --out <work_dir>`
2. Generate via **Template 3** (`Image 1` = Hybrid Domino Guide, `Image 2` = locked Master Craft Twin).
3. Commit & verify `(+0, +0)` shift and `MAE < 8`:
   ```bash
   node <SKILL_DIR>/scripts/domino_pixel_pipeline.mjs commit <TILE> <raw_img> --out <work_dir>
   ```
4. Once `100%` covered, run mandatory visual audits:
   - `seam-audit` (300% 4-junction contact sheet)
   - `checkpoints` (300% locked-checkpoints comparison)
   - Full `3× Point` (`1920×1080`) architectural closure audit.

### Stage 4 — Surgical Storytelling, Foliage Unbinding, Palette Cluster & 1:1 Character Gate
1. Unbind any stiff 3D foliage or cloned props via local `256×144` crops (**Templates 4–6**) and splice back strictly inside ROI via `domino_pixel_pipeline.mjs patch`.
2. Optional hard-cluster finisher: `domino_pixel_pipeline.mjs quantize --in <final.png> --colors 64 --out <final_q64.png>` (Lab `+dither`).
3. **Mandatory 1:1 Character-In-Scene Gate**: Composite a real `1:1` pixel-locked RPG character sprite (e.g., from `nb3-pixel-character-craft`) onto an open walkway at `2×–3.2×` game zoom to verify unified 1px outline weight, wall texture density, and door/counter scale!

---

## 3. Mode B — Pure-2D `5.25×` Domino Reforge / Worldview Reskin (No 3D)

Best for **transforming or rebuilding a `640×360` 2D isometric layout into a 100% original worldview** without building a 3D model.

1. **Phase 1 — Worldview De-Anchoring & Step 1 Shell (`640×360`)**:
   - Explicitly purge all source-culture architectural tropes, characters, weather overlays, and UI using **Templates 1–2** in [mode-pure2d-prompts.md](./references/mode-pure2d-prompts.md).
   - For **interiors**, generate an **empty architectural shell** keeping native sunlit/shaded floors and cast shadows intact (0 furniture — never run destructive floor-wiping scripts), then birth furniture directly at `5.25×`.
   - Downsample Step 1 via `-filter Mitchell -resize 640x360!` and inspect with a `64×36` coordinate grid via `<SKILL_DIR>/scripts/domino_tile_tools.py`.
2. **Phase 2 — `3×3` Chain-Locked `5.25×` Domino Reforge (Right → Center → Left)**:
   - Right (`x=384`): `T1 (384,0)` → `T2 (384,108)` → `T3 (384,216)`
   - Center (`x=184`, `56px` overlap): `T4 (184,144)` → `T5 (184,0)` → `T6 (184,216)` *(L-anchor)*
   - Left (`x=0`, `72px` overlap): `T7 (0,0)` → `T8 (0,108)` *(L-anchor)* → `T9 (0,216)` *(L-anchor)*
   - Build Hybrid Domino Guides with `domino_tile_tools.py`, generate with **Template 3** in [mode-pure2d-prompts.md](./references/mode-pure2d-prompts.md), extract via `-filter Box -resize 256x144!`, and verify `(+0, +0)` via `domino_tile_tools.py verify-composite`.
3. **Phase 3 — 300% 4-Junction Seam Audit & Zero-Prop-Touch Floor Harmonization**:
   - Run `domino_tile_tools.py seam-audit` across `(140,88)`, `(335,88)`, `(136,196)`, `(340,196)` at `300%`.
   - For pure ground/grass tint unification without geometry changes, use 4-connected flood-fill bounded by 1px dark prop outlines (`lum < 58`) so `0` prop pixels are touched.

---

## 4. Mode C — Zero-Re-Feed `5.25×` Non-Destructive Prop Replacement

Best for **upgrading or swapping furniture/props on an existing master map (`640×360` or multi-screen)** with **0 bytes modified on the base master** and **bit-for-bit `MAE = 0.000000` reconstruction**.

Full playbook in [lossless-525x-reforge-and-extract.md](./references/lossless-525x-reforge-and-extract.md):
1. **Read-Only Master**: Freeze the base map (`SHA-256` asserted unchanged) — never repeatedly re-feed the full map.
2. **Pure `5.25× Point` In-Context Paint**: Composite the `32.0 ortho-px/m` replacement guide at `256×144` inside its real room context, upscale the full tile with `-filter Point` to `1344×756`, pair with a same-scale `5.25× Point` Craft Twin, generate, and `-filter Box` extract.
3. **V2 3-Pass Semantic Extract**:
   - *Pass 1*: Foreground closed `#2b171b` silhouette (`+6–8px` whole-prop envelope — zero mid-chair slicing).
   - *Pass 2*: Cast shadow as relative luminance multiply on the untouched floor/rug (zero grey floor disks).
   - *Pass 3*: Independent foreground railings/handrails composited cleanly on top.
4. **Binary-Alpha Lossless Layers (`[rep_m]`-Only Write-Back)**: Export tight per-zone RGBA PNGs (`alpha ∈ {0, 255}`) indexed in `manifest.json`. Verify `shift = (+0, +0)`, `within-5×5 std < 18`, `p92_edge >= 82` (target `94–119`), `0` pure black (`< 14`), and `MAE = 0.000000` reconstruction.

---

## 5. Next Step in the Pixel Barista Pipeline

Once your static `640×360` or multi-screen isometric scene is signed off, hand it to **`pixel-water-and-25d-layers`** to add stepped `7/9 FPS` pixel water shaders, `walk` + `elevation` SDF navigation, and `2.5D` depth occlusion for Godot 4 and Web Canvas2D!

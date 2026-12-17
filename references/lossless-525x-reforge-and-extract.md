# Mode C — Zero-Re-Feed `5.25×` Lossless Reforge & V2 3-Pass Extract Playbook

Production reference for upgrading or replacing furniture and props in `2:1` isometric pixel-art scenes (`640×360` or multi-screen `@ 32.0 ortho-px/m`) to studio sharpness even at `3.20×` close gameplay zoom — with **0 bytes modified on the base master**, **0 floor destruction**, and **0 cross-zone regressions**.

---

## 1. Camera & Multi-Screen Metric Lock (`32.0 ortho-px/m`)

Never bake 45%–50% empty sea or blank plaza tiles into an oversized monolithic PNG (it inflates `256×144` `5.25×` tile counts quadratically). Lock the character metric at `32.0 ortho-px/m` (`1.8m` character ≈ `58px` inside a `64×64` sprite frame) and pick the tight active architectural canvas by scene tier:

| Scene Tier | Approved Logical Canvas | `5.25×` Tile Budget | Runtime Engine Rule |
| :--- | :--- | :---: | :--- |
| **Compact Single-Screen Scene** | **`640×360`** | `9` tiles (`3×3`) | Classic `1×` screen (`32–36px` character tier) |
| **Small / Medium Shop or Room** (`58px` HD chars) | **`960×540`** | `12–16` tiles | `1–1.5×` scrollable camera; highest craft-to-cost ratio |
| **Flagship Multi-Zone Social Hub** (`58px` HD chars) | **`1280×720` – `1440×900`** | `18–28` tiles | Bake building + tight sidewalk border; render outer sea/plaza procedurally |
| **Exterior Street / Town District** (`58px` HD chars) | **Modular `1280×720` or `1024×640` blocks** | `16–24` tiles / block | Stitch/portal modular blocks sharing `32.0 ortho-px/m` |

---

## 2. Why Pure `5.25× Point` Guides Kill Sub-Pixel Haze

Feeding a smooth `-filter Mitchell` interior guide with fine-detail prompts (marble veining, thin wire cages, micro-grates) tempts NB3 to abandon the `5.25×5.25` logical pixel grid and draw `2.6×` sub-pixels (`within-5×5 std > 22`). When downsampled via `-filter Box -resize 256x144!`, those sub-pixels average into milky fog.

### The 4 Sharp-Cluster Pixel-Craft Laws
1. **Pure `5.25× Point` Block-Locked Guide**: Quantize & composite the color-matched `32.0 ortho-px/m` 3D prop guide cleanly at **`256×144` FIRST**, then upscale the **ENTIRE `256×144` tile with `-filter Point -resize 1344x756!`**. Pair with a same-scale `5.25× Point` **Craft Twin** matching that zone's material family.
2. **Outline-Free Soft Floors vs. `100%` Closed `1`-Block `#2b171b` Prop Contours**: Floors, stone pavers, and woven rugs stay soft and outline-free; EVERY foreground prop (tables, chairs, mugs, plates, cakes, espresso machines, planters) gets an unbroken `1`-block `#2b171b` / `#2a1b24` dark espresso-plum outline and chunky `3–4`-tone flat shading clusters.
3. **ZERO Milky Frosted Glass Haze**: Draw display cases with crisp `1`-block glass edges and zero translucent white fog; display fewer, bolder dark-outlined items (`4–6` logical pixels each) instead of dense noisy micro-dots.
4. **Wide Clean Wood Panels Over Tight Pinstripes**: Replace `1px` vertical slat pinstripes (which box-average into muddy brown) with wider clean honey-oak / walnut panels separated by crisp `1`-block structural seams.

---

## 3. Extract & Replace Golden 4-Step Loop (V2 Anti-Clipping Standard)

> **Core Principle**: NEVER crop a prop onto a blank transparent/magenta background to repaint in isolation (breaks room lighting, shifts perspective `2–5px`, and leaves sticker edges). ALWAYS **In-Context Paint at `5.25×`**, then **3-Pass Semantic Extract** into non-destructive lossless layers.

### Step A — Clean Plate vs. Read-Only Master Setup
- **Brand-New Scenes (Recommended)**: Author the **Clean Plate** (empty floors, patterned rugs, walls, railings, exterior pavers, flat turf) separately from BOTH replaceable interior furniture AND standalone exterior organic props (trees, bushes, planters) so old-prop erasure is never needed and Domino grid lines never slice organic canopies.
- **Exterior Smooth Terrain Seam Prevention**: On large low-frequency exterior terrains (meadow turf, snowfields, wide plazas), apply an `8–16px` low-frequency exposure/luminance feather (or minimum-cost seam curve) across flat ground while keeping crisp grass tufts, flowers, and architecture unblurred.
- **Existing Maps**: Freeze the original base master as **100% READ-ONLY** (`SHA-256` asserted unchanged on every run). Work on a staging copy (`working_master.png`) solely to compute per-zone lossless diffs.

### Step B — In-Context `5.25×` Domino Replace
1. Crop a tight `256×144` local window around 1–2 furniture groupings (keeping surrounding floors, walls, and adjacent already-finished tiles inside the frame as lighting & style anchors).
2. Composite the `32.0 ortho-px/m` 3D prop replacement cleanly at `256×144`, upscale to `1344×756` with `-filter Point`, generate via NB3 with your matching `5.25× Point` Craft Twin, and extract back via:
   ```bash
   magick <raw_1344x756.png> -filter Box -resize 256x144! <tile_256x144.png>
   ```
3. Verify `shift = (+0, +0)` against anchor pixels, apply anchor-region exposure calibration (`post_MAE` typically `1.3–5.2`), and assert `0` pure black (`#000000` / `< 14` luminance).

### Step C — V2 3-Pass Semantic Extract (Eliminates Hard-Mask Clipping & Rug Bites)
NEVER stamp a raw rectangular crop onto `working_master`. Separate extraction into **3 strict passes**:

1. **Pass 1 — Foreground Silhouette (`+6–8px` Whole-Prop Envelope)**:
   - Assign each physical furniture piece to **one owning tile** with a `+6–8px` outer margin beyond the 3D guide silhouette so curved chair backs/armrests are NEVER sliced vertically by an adjacent tile's anchor boundary.
   - Extract strictly the closed `#2b171b` dark-outlined prop silhouettes — **0 surrounding floor pixels carried over**.
2. **Pass 2 — Translucent Cast Shadow Multiply + Periodic Rim Repair (Zero Floor Disks)**:
   - NEVER paste plain grey/tan 3D floor disks over patterned floors (gingham rugs, herringbone parquet, checkerboard tiles).
   - Derive cast shadow purely as a relative luminance multiplier applied onto the **untouched Read-Only Master floor/rug**.
   - Only where an older, wider legacy prop peeks out beyond the new prop's silhouette, reconstruct strictly those exposed rim pixels using the adjacent `2:1` periodic weave/grout pattern sampled from the untouched Read-Only Master.
3. **Pass 3 — Independent Foreground Top-Overlay (Railings / Handrails / Foliage)**:
   - When furniture sits behind a balustrade, stair handrail, or foreground branch, paint the furniture completely behind the rail, then composite the crisp foreground rail/post cleanly on top via `Top-Overlay` / `depth_layers`.

### Step D — `[rep_m]`-Only Write-Back & Binary-Alpha Lossless Layer Export
- **Strict Non-Regression Invariant (`[rep_m]`-Only Write-Back)**: When hotfixing a single tile whose `256×144` bbox overlaps neighboring zones, write pixels back **strictly indexed by `[rep_m]`** — NEVER overwrite the full `256×144` tile rectangle on `working_master`!
- **Per-Zone Tight Binary-Alpha Lossless Patch (`manifest.json`)**:
  - Group changed pixels (`working_master != read_only_master`) cleanly by functional zone (`layer_bar`, `layer_main_hall`, `layer_sidewalk`, etc.).
  - Export each zone as a tight-cropped RGBA PNG with **strict binary alpha (`alpha ∈ {0, 255}`, `0` semi-transparent fringe pixels)** and index in `manifest.json`:
    ```json
    [
      { "id": "layer_bar_525", "title": "Artisan Bar (5.25x)", "file": "layers/layer_bar_525.png", "x": 918, "y": 630, "w": 253, "h": 168 }
    ]
    ```
  - **Mandatory Mathematical Gate**: Assert compositing all `manifest.json` layers over untouched Read-Only Master reproduces `working_master.png` with **bit-for-bit `MAE = 0.000000`**, `0` uncovered pixels, and Read-Only Master `SHA-256` unchanged.

---

## 4. Quantitative & Visual Sign-Off Gates

Every tile & final zone MUST pass ALL 6 gates before sign-off:
1. **Alignment & Exposure**: `shift = (+0, +0)`, low calibrated `post_MAE`, `0` pure black (`< 14`).
2. **Grid Crispness (`500%` Microscopy)**: `within-5×5 std < 18`, `p92_edge >= 82` (studio benchmark target `94–119`).
3. **Zero Floor & Seam Damage**: `0` bleached floor patches, `0` grey floor disks biting rugs, `0` vertical chair clips, `0` rail-edge wedges.
4. **Bit-for-Bit Lossless Integrity**: Read-Only Master `SHA-256` unchanged + `MAE = 0.000000` layer reconstruction + `0` non-binary alpha pixels.
5. **Gameplay Zoom Audit (`3.20×` Live Browser / Engine)**: Inspect every zone live at gameplay zoom (`0` console/network errors).
6. **Character Seat & Scale Parity**: Verify `1:1` sprite standing/sitting on updated furniture aligns cleanly on cushions with unified ink weight.

---

## 5. Permanently Banned Dead-Ends (Never Repeat)

1. **`512×288` Wide-Angle Crops + Python `LANCZOS` Chair/Table Stretching**: Produces `4×` coarser resolution, smeared outlines, and warped rugs. Always fix proportions in 3D at `32.0 ortho-px/m` and forge at focused `256×144` (`5.25×`).
2. **Algorithmic Floor-Wiping (`floor_inpaint`) + `#FF00FF` Magenta Chroma-Key Furniture Stickers**: Destroys hand-painted floor texture and creates floating disconnected stickers.
3. **Repeated Full-Map Monolithic Re-Feeding**: Causes compounding generational blur and drift across untouched zones. Keep the base master **Read-Only** forever.
4. **Full `256×144` Tile BBox Reset During Single-Zone Hotfixes**: Overwrites adjacent completed zones sharing the tile's bounding box. Always index write-backs strictly by `[rep_m]`.

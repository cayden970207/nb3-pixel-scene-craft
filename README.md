# 🏛️ Nano Banana 3 Pixel Scene Craft (`nb3-pixel-scene-craft` · V6.2)

> **Part of the [☕ Pixel Barista](https://github.com/cayden970207/pixel-barista) curated open-source pixel-art game craft collection.**  
> **Turn a 3D Greybox (Zero Blender Required!) or 2D Layout into Crisp, Seam-Free, Playable `2.5D` Isometric Pixel Game Worlds — With `1:1` Characters Walking, Sitting & Occluding Inside Them.**  
> **不用会手绘像素、零 Blender 也能上手：把 3D 灰盒或 2D 构图一步步做成精致、无缝、可漫步/可入座/带 2.5D 遮挡的 `5.25×` 等距像素游戏场景。**

![4-World Live Isometric Pixel Showcase — Library, Coastal Street, Magic Tavern, Vinyl Cafe](./samples/showcase_4worlds_hero.png)

![3D Greybox to 5.25x Hand-Pixeled Isometric Street Wipe](./samples/demo_scene_greybox_to_pixel.gif)

---

## 💡 What Does This Skill Do For You? / 这套 Skill 到底能帮你做什么？

If you love cozy isometric pixel worlds (*Witchbrook*, *Stardew Valley*, *Octopath*, *Habbo*) and have tried prompting an AI image generator to build game maps, you have probably hit the same 4 brick walls:

1. **Blurry "Pixel Soup"**: Generating a full map in one wide image gives each logical pixel only `1.4×–2.1×` real pixels — turning pixel art into smudgy AI airbrush mist.
2. **Crooked Architecture & Broken Scale**: Walls tilt, stairs don't line up, and chairs look either giant or microscopic next to your `64×64` character sprite.
3. **Unplayable Flat Pictures**: Even if an AI image looks nice, it has no walkability grid, no `2.5D` depth occlusion (characters can't walk behind tables/bookshelves/trees), and no seat anchors.
4. **Blurry Re-Feeds**: Asking AI to change one table or counter blurs the entire floor and destroys your lighting.

**`nb3-pixel-scene-craft` gives your AI coding agent (Antigravity, Claude Code, Cursor, Codex) an end-to-end engineering pipeline** that fixes all 4 problems — even if you have **zero Blender skills** and **no image-generation API key** (works with free/web Gemini & Google Flow drag-and-drop relay!).

> **A sincere note**: This open-source skill is still evolving and not 100% magic — complex scenes still take iteration. We built it to empower pixel-art lovers and solo builders who can't hand-pixel an entire world from scratch, **never to replace human pixel artists**, who remain the true soul of games.

---

## 🎮 1. Playable 2.5D Proof — Not Static AI Pictures!

Every scene below was built with this pipeline and runs live in a playable `2.5D` engine with `1:1` pixel-locked characters (from sibling skill [`nb3-pixel-character-craft`](https://github.com/cayden970207/nb3-pixel-character-craft)) walking, climbing stairs, sitting, and passing behind bookshelves, counters, and railings:

| 📚 Atrium Library (2.5D Bookshelf Occlusion) | 🌸 Coastal Vinyl Cafe (Sakura Tree & Bar) | 🧪 Maple Magic Tavern (Stairs, Cauldron & Hearth) |
| :---: | :---: | :---: |
| ![Atrium Library Live Playable Walk](./samples/demo_live_library_walk.gif) | ![Coastal Vinyl Cafe Live Playable Walk](./samples/demo_live_cafe_walk.gif) | ![Maple Magic Tavern Live Playable Walk](./samples/demo_live_tavern_walk.gif) |

*Real screen-recording captures from live HTML5 Canvas2D playable scenes — zero manual touch-ups, unified `1px` structural outlines and `1:1` character scale.*

---

## 🧭 2. How It Actually Works — Visual Step-by-Step Walkthrough

Instead of praying over a 500-word prompt, the skill splits scene creation into **5 visual, verifiable stages**:

### Step 0 · Lock Structure with a 3D Greybox — Zero Blender Required!
**Core idea**: *Let a 3D orthographic greybox lock 100% of perspective, floor heights, stairs, and character scale; let Nano Banana 3 focus purely on pixel craftsmanship, texture, and lighting.*

Watch how an untextured 3D blockout transforms pixel-for-pixel (`+0, +0`) into our warm wooden **Atrium Library**:

![Atrium Library: 3D Greybox to Pixel Art](./samples/showcase_library_greybox_to_pixel.png)

**Don't know Blender? You don't need it!**  
The skill ships a **Zero-Blender Parametric Three.js 7-Pass Exporter** (`scripts/threejs_7pass_template.html`). Describe your layout to your Agent, and code generates an exact `30.0°` `2:1` isometric 3D scene that exports **6 engineering layers in one click** — *before spending a single AI image generation*:
1. **Clean Plate** (empty floor/walls, 0 replaceable furniture)
2. **Storybook Color Greybox** (warm sunlit highlights + cool plum/indigo shadows to kill muddy AI brown)
3. **Zero-AA Prop IDs** (flat RGB masks for pixel-exact furniture extraction)
4. **Foreground Top-Overlay RGBA** (beams & railings so characters never clip)
5. **16-Bit Depth Map + Auto Raycast Walk Nav Grid** (ready for Godot 4 / Unity / Phaser / Canvas2D!)
6. **1:1 Character Scale Check** (`57–58px` character verified against doors & counters)

![Zero-Blender Three.js 6-Pass Greybox Exporter](./samples/showcase_threejs_6pass_greybox.png)

---

### Step 1 & 2 · Lock Your Style (`C0` Pilot Gate) → `5.25×` Domino Reforge → Seamless V5.2 Bridge
Never generate a full map in one blurry `1.4×` shot!
1. **Pilot Gate (`C0` Single Tile First)**: Your Agent crops ONE material-rich `256×144` center tile, upscales it to **`5.25×` (`1344×756` / 2K)**, and paints it with Nano Banana 3. You inspect it at `300%` next to a `1:1` character **before** spending credits on the rest of the map!
2. **`5.25×` Overlapping Domino Expansion**: Once you approve `C0`, your Agent expands outward tile by tile — using **your own locked `C0`** as the Craft Twin so the entire map looks hand-pixeled by one studio artist.
3. **DP Restitch + V5.2 Seam-Bridge**: Even with `(0, 0)` pixel alignment, tile borders can leave subtle straight lines. `scripts/domino_v52.py` runs Dynamic Programming minimum-energy stitching (`--margin 12`), automatically scans every 32px border segment, and surgically bridges any detected seam without touching the rest of the map!

**Works across totally different art styles** — here is a Zero-Blender `640×360` (`9`-tile) **Painterly-Woodland Waterfall Exterior** + its `400%` microscopy **V5.2 Seam-Bridge Before vs. After** proof (straight-line seam gradient ratio cut from **`2.893 → 1.063`**):

![Zero-Blender Painterly-Woodland Waterfall Exterior](./samples/showcase_morning_cascade_exterior.png)

![V5.2 Seam-Bridge 400% Before vs After Microscopy](./samples/showcase_seam_bridge_400pct.png)

---

### Step 3 · Swap Furniture Anytime Without Blurring Your Floors (`Mode C` Lossless Layers)
Once your empty shell (**Clean Plate**) is finished, the skill freezes it **Read-Only (`SHA-256` locked)** — you NEVER re-feed the full map to edit furniture!

Instead, furniture zones are painted at pure `5.25× Point` scale and extracted as tight **binary-alpha lossless patches (`alpha ∈ {0, 255}`, `MAE = 0.000000`)**. Floors, rugs, and magic circles stay **100% untouched**:

![Maple Magic Tavern: Frozen Read-Only Clean Plate vs Full 5.25x Lossless Props](./samples/showcase_tavern_cleanplate_to_props.png)

And here is that exact lossless `5.25×` furniture architecture scaled up to a multi-screen **`1920×1280` Coastal Vinyl Cafe** — inspected live at **`3.20×` gameplay camera zoom** across 6 zones (espresso pastry bar, vinyl DJ wall, sakura co-working hall, 2F brass porthole mezzanine, sunken lounge pit, sidewalk bistro):

![Coastal Vinyl Cafe Live 3.20x 6-Zone Gameplay Proof](./samples/showcase_cafe_live_6zones.png)

---

### Step 4 · Character Style Harmony & Scaling Up to Entire Connected Streets!

#### A. Match Your Characters 100% to Your Scene's Brushwork
Drop a `5.25×` crop of your finished scene as a Craft Twin and your characters blend seamlessly — whether your world uses crisp `1px` **Storybook Ink** (`#2b171b`) OR soft **Painterly-Pixel** brushwork:

![400% Character-to-Scene Style Harmony Comparison](./samples/showcase_char_harmony_400pct.png)

#### B. Scale Seamlessly From One Room (`640×360`) to a Multi-Zone City (`2,368×720+`)
Using the exact same Zero-Blender Three.js contract and `5.25×` Domino toolchain, we scaled up to **Pixel Valley** — a `2,368×720` double-camera coastal high street (`Promenade` + `Canal Lane`) with **5 original shopfronts** and **`0.000px` cross-camera overlap error**, plus crisp `1:1` 2.5D hand-pixeled street trees composited onto empty tree pits (eliminating blurry AI tree mush!):

![Pixel Valley 2368x720 Double-Camera Continuity Proof](./samples/showcase_pixel_valley_continuity.png)

![3D Greybox vs 5.25x Hand-Pixeled Full Street Split Comparison](./samples/scene_greybox_to_pixel.png)

---

## 🎯 3. Which Mode Should I Use? / 我该用哪种模式？

One skill, **3 clean modes** — pick whichever matches what you already have:

| What You Want To Do | Mode to Use | What Happens |
| :--- | :--- | :--- |
| **"Build a brand-new room, shop, courtyard, or street from scratch (no Blender needed!)"** | **Mode A — 3D Greybox → `5.25×` Pixel Art** *(Recommended)* | Agent builds a Zero-Blender Three.js 7-pass greybox (or takes your Blender/SketchUp export) → `C0` Pilot Swatch → Overlapping Domino Reforge → DP Restitch & Audit |
| **"I already have a 2D isometric scene and want to reskin it into my own worldview (e.g., Xianxia / Sci-Fi / Cozy)"** | **Mode B — Pure-2D `5.25×` Worldview Reskin** | Zero 3D modeling → Worldview De-Anchoring Shell → `3×3` Chain-Locked `256×144` Domino Tiles → `300%` 4-Junction Seam Audit |
| **"I already have a finished pixel map and want to upgrade/swap furniture or fix a small spot without blurring the floor"** | **Mode C — Lossless Prop Patching & `1:1` Micro-Fix** | Freezes your Master Read-Only → Pure `5.25× Point` prop paint → Binary-alpha lossless patch (`MAE = 0.000000`) or `1:1` surgical micro-patch (`shift = (+0, +0)`) |

### 🪜 Start Small First! (Recommended Scale Ladder)
Don't start your first test with a 42-tile city! Follow the **Start-Small Ladder** so you get a gorgeous win in minutes:
1. **Starter (`640×360` · `3×3` = `9` tiles · ~3–5 min)**: Cozy cafe corner, bedroom, shrine, or waterfall clearing — locks your `C0` art style & outline weight fast.
2. **Medium Hub (`960×540` · `24` tiles)**: Full multi-room interior like our Maple Magic Tavern.
3. **District / City (`1280×720` → `2368×720+` · `42+` tiles)**: Full multi-zone street with `4-Lane` parallel wavefront & `192×720` cross-zone pixel locking.

### 🔌 Works Everywhere — Even With ZERO Image API Key!
- **Auto Mode (API)**: Your Agent calls its built-in Nano Banana 3 image tool (or `scripts/toapis_nb3.py` via `TOAPIS_API_KEY`).
- **Zero-API Web Relay Mode**: No API key? No problem! Your Agent builds the exact `1344×756` Hybrid Domino Guide (`Image 1`), Craft Twin (`Image 2`), and copy-paste prompt — you drag them into **Gemini / AI Studio / Google Flow web**, download the image, and your Agent automatically runs `Box` extraction, `(+0, +0)` shift lock, DP restitching, and QA!

---

## 🚀 4. 30-Second Install & Copy-Paste Prompts

Works with **Antigravity**, **Claude Code**, **Cursor**, **Codex**, or standalone CLI!

```bash
# Universal one-line install (Antigravity / Claude Code / Cursor / Codex)
npx skills add cayden970207/nb3-pixel-scene-craft

# Or Antigravity global skill
git clone https://github.com/cayden970207/nb3-pixel-scene-craft.git ~/.gemini/config/skills/nb3-pixel-scene-craft

# Or project-local (.agents/skills/)
git clone https://github.com/cayden970207/nb3-pixel-scene-craft.git ./.agents/skills/nb3-pixel-scene-craft
```

### 💬 Just Tell Your Agent Any of These After Installing:

- **🌱 Start Small Zero-Blender Mini-Scene (`640×360` · 9 Tiles)**:  
  *“用 `nb3-pixel-scene-craft`（Mode A）帮我零 Blender 搭一个 `640×360` 九宫格的温馨森林面包房等距像素场景，先导出 3D 灰盒和 `C0` 风格母版给我验收，通过后再铺满 9 块瓦片并跑无缝质检。”*
- **🏛️ Full 3D Greybox → `5.25×` Pixel Street / Interior (Mode A)**:  
  *"Use `nb3-pixel-scene-craft` (Mode A) to turn my 2:1 orthographic greybox into a crisp 5.25x isometric pixel scene. Start with the pre-paint structural audit and C0 hero swatch before expanding the remaining Domino tiles."*
- **🎨 Pure-2D Worldview Reskin (Mode B — Zero 3D)**:  
  *"Use `nb3-pixel-scene-craft` (Mode B) to transform this 640x360 isometric layout into an Eastern Xianxia courtyard using 3x3 overlapping 5.25x Domino tiles and run the 300% seam audit."*
- **🪑 Lossless Furniture Upgrade / `1:1` Micro-Patch (Mode C)**:  
  *"Use `nb3-pixel-scene-craft` (Mode C) to upgrade the cafe counter and tables on my Read-Only master via pure 5.25x Point guides and export binary-alpha lossless patches (`MAE = 0.000000`) without re-feeding the full map."*

---

## ⚙️ 5. Under the Hood — V6.2 Studio Toolchain & CLI Reference

<details>
<summary><strong>Click to expand V6.2 Engineering Upgrades, Pure-Python CLI Commands & Repo Tree</strong></summary>

### 🔥 What's New in V6.2 (6 Studio-Verified Upgrades)
1. **Start-Small Scale Ladder (`640×360` → `960×540` → `1280×720+`)**: Validates `C0` ink weight & albedo on 9 tiles before scaling to multi-zone streets.
2. **Pure-Python V6.2 Domino & Seam-Bridge Toolchain**: `scripts/domino_v52.py` (DP minimum-energy `restitch`, V5.2 `bridge-guide`/`bridge-apply`, `scan-seams`, `lock-master --chmod-readonly`), `scripts/atomic_domino.py` (`fcntl.flock` race-free concurrency), `scripts/water_25d_utils.py`, `scripts/qa_scene_audit.py`, and `scripts/threejs_7pass_template.html`.
3. **Route A No-Tree 3D Greybox + `1:1` `2.5D` Tree Sprites**: Empty circular stone soil pits in 3D greybox (`canopy_px == 0`) so crisp `1:1` hand-pixeled 2.5D trees composite onto pit anchors with automatic `2×2` Bayer X-Ray occlusion.
4. **Mandatory Pre-Paint 3D Structural Audit Gate**: `200%` 6-panel zoom + mesh-collision + navigation audit BEFORE painting any tiles.
5. **Cool-Grey Ground Albedo & Anti-Domino Chromatic Drift (`R - B ≤ 18`)**: Keeps walkable paving neutral cool-grey so real-time game lighting drives morning/sunset/night cleanly.
6. **Mandatory Post-Assembly Full-Map Audit + `4-Lane` Wavefront**: `scripts/audit_map_completeness.py` scans assembled canvases for seams, chromatic drift, missing props, and ghost remnants, paired with `uint16 (R*256+B)` overflow-safe depth16 decoding.

### 🛠️ CLI Quickstart (V6.2 Pure-Python)
Requires Python 3 (`pillow`, `numpy`, `scipy`) — zero ImageMagick needed for V6.2 Mode A!

```bash
# 1. Initialize V6.2 Domino workspace from your 30-deg 2:1 3D greybox
python3 scripts/domino_v52.py init \
  --guide my_scene/01_color.png \
  --out my_scene/work_domino \
  --double-key \
  --hard-mask my_scene/02_hard_mask.png \
  --erode-margin 12

# 2. Build & commit tiles race-free (sequential or 4-Lane Even/Odd Wavefront)
python3 scripts/atomic_domino.py guide --work my_scene/work_domino --tile C0
python3 scripts/atomic_domino.py commit --work my_scene/work_domino --tile C0 --raw my_scene/raw/c0.png --max-shift 3

# 3. DP minimum-energy restitch + Mandatory Full-Map Seam, Chromatic-Drift & 3D Completeness Audit
python3 scripts/domino_v52.py restitch --work my_scene/work_domino --out my_scene/Master_DP.png --margin 12
python3 scripts/audit_map_completeness.py \
  --master my_scene/Master_DP.png \
  --maps-dir my_scene/maps \
  --out-dir my_scene/audit_report \
  --max-rb 18.0 --max-delta-rb 15.0

# 4. Freeze signed-off Master Read-Only with SHA-256 lock
python3 scripts/domino_v52.py lock-master \
  --master my_scene/Master_DP.png \
  --out-json my_scene/Master_DP.lock.json --chmod-readonly
```

### 📁 Repository Structure
```text
nb3-pixel-scene-craft/
├── SKILL.md                                      # V6.2 Unified 3-mode Agent Skill runbook & guardrails
├── README.md                                     # Bilingual visual showcase & walkthrough
├── LICENSE                                       # CC0-1.0 (samples) + MIT (scripts/docs)
├── references/
│   ├── v62-studio-production-gates.md            # V6.2 6-pillar studio playbook & Start-Small ladder
│   ├── mode-greybox-prompts.md                   # Cool-grey, empty-pit, 1:1 surgical patch & seam-bridge prompts
│   ├── mode-pure2d-prompts.md                    # Pure-2D worldview de-anchoring & 3x3 Domino prompts
│   ├── anti-shoebox-and-scale.md                 # 5 Anti-Shoebox rules & world scale spec (Tier S–XL)
│   ├── blender-greybox-handoff.md                # 6-rule 3D/Blender export handoff checklist
│   └── lossless-525x-reforge-and-extract.md      # Mode C zero-re-feed V2 3-pass extract playbook
├── scripts/
│   ├── domino_v52.py                             # V6.2 Pure-Python Domino, DP restitch, Seam-Bridge & lock CLI
│   ├── atomic_domino.py                          # Portable fcntl.flock wrapper for 4-Lane parallel painting
│   ├── audit_map_completeness.py                 # Mandatory Full-Map Seam, Chromatic-Drift & 3D Completeness Audit
│   ├── qa_scene_audit.py                         # Pixel-cluster & outline forensics audit
│   ├── water_25d_utils.py                        # Zero-dry-bleed WaterUnderbed & 2.5D helpers
│   ├── asset_extractor_v2.py                     # Mode C V2 3-pass binary-alpha prop extractor
│   ├── threejs_7pass_template.html               # Zero-Blender Three.js 30-deg 2:1 7-pass exporter (uint16 depth16)
│   ├── domino_pixel_pipeline.mjs                 # Legacy Mode A/C Node.js + ImageMagick Domino pipeline
│   ├── domino_tile_tools.py                      # Mode B Python + ImageMagick 3x3 Domino tools
│   └── toapis_nb3.py                             # Optional async NB3 runner (reads TOAPIS_API_KEY env)
└── samples/
    ├── showcase_4worlds_hero.png                 # 4-World Hero Gallery (Library, Street, Tavern, Cafe)
    ├── demo_scene_greybox_to_pixel.gif           # Animated 3D Greybox -> 5.25x Street wipe
    ├── scene_greybox_to_pixel.png                # Full 1280x720 50/50 split comparison
    ├── demo_live_library_walk.gif                # Live 2.5D Atrium Library playable walk
    ├── demo_live_cafe_walk.gif                   # Live 2.5D Coastal Vinyl Cafe playable walk
    ├── demo_live_tavern_walk.gif                 # Live 2.5D Maple Magic Tavern playable walk
    ├── showcase_library_greybox_to_pixel.png     # Step 0: 3D Greybox -> Atrium Library pixel art
    ├── showcase_threejs_6pass_greybox.png        # Zero-Blender Three.js 6-Pass exporter QA board
    ├── showcase_morning_cascade_exterior.png     # Multi-style Painterly-Woodland waterfall exterior
    ├── showcase_seam_bridge_400pct.png           # V5.2 Seam-Bridge 400% microscopy proof
    ├── showcase_tavern_cleanplate_to_props.png   # Mode C: Read-Only Clean Plate -> 5.25x Lossless Props
    ├── showcase_cafe_live_6zones.png             # Coastal Vinyl Cafe 3.20x 6-Zone live gameplay proof
    ├── showcase_char_harmony_400pct.png          # 400% Character-to-Scene style harmony proof
    └── showcase_pixel_valley_continuity.png      # 2368x720 double-camera street continuity proof
```

</details>

---

## ☕ 6. Complete Your Pixel Game with Pixel Barista

We organize all our open-source pixel-art skills inside **[☕ Pixel Barista](https://github.com/cayden970207/pixel-barista)** so you can browse by game-craft need and install only the modules you want:

| Skill | What It Builds | One-Line Install |
| :--- | :--- | :--- |
| **🏛️ [`nb3-pixel-scene-craft`](https://github.com/cayden970207/nb3-pixel-scene-craft)** *(This Repo)* | `2:1` Isometric pixel interiors, exteriors, streets & lossless prop layers | `npx skills add cayden970207/nb3-pixel-scene-craft` |
| **🎨 [`nb3-pixel-character-craft`](https://github.com/cayden970207/nb3-pixel-character-craft)** | `iso8` / `topdown4` / `side2` (MapleStory) & `quad_iso8` quadruped pet spritesheets + 14 NPC actions | `npx skills add cayden970207/nb3-pixel-character-craft` |
| **🌊 [`pixel-water-and-25d-layers`](https://github.com/cayden970207/pixel-water-and-25d-layers)** | Stepped `7/9 FPS` pixel water shaders (Ocean, Waterfall, Creek, Pond) + SDF Walk & 2.5D Depth for Godot 4 & Web | `npx skills add cayden970207/pixel-water-and-25d-layers` |

### 🗺️ Roadmap & Community
We're continuously polishing `nb3-pixel-scene-craft` (faster large-map workflows, even cleaner seam/prop automation) and expanding **[☕ Pixel Barista](https://github.com/cayden970207/pixel-barista)** toward more classic game perspectives — including **Top-Down (`3/4`) RPG pixel scenes** next!  
Issues, edge-case bug reports, showcase screenshots, and PRs are warmly welcome!

## 📜 License
- **`samples/`**: **CC0 1.0 Universal (Public Domain)**
- **`scripts/`, `references/`, `*.md`**: **MIT License**

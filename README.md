# 🏛️ Nano Banana 3 Pixel Scene Craft (`nb3-pixel-scene-craft` · V6.2)

> **Part of the [☕ Pixel Barista](https://github.com/cayden970207/pixel-barista) curated pixel-art game craft collection.**  
> **Turn 3D Orthographic Greyboxes or 2D Layouts into Studio-Grade `5.25×` Hand-Pixeled `2:1` Isometric Game Scenes — Start Small (`640×360` 9 Tiles) and Scale Seamlessly to Multi-Zone Walkable Cities (`2368×720+`) with Zero Pixel Soup, Zero Shift `(+0, +0)`, Zero Chromatic Drift, and Zero Tile Seams.**  
> **将 3D 正交灰模或 2D 构图重铸为工作室级 `5.25×` 等距手绘像素场景：推荐从小地图（`640×360` 九宫格）快速验证起步，平滑扩展至多街区无缝大地图——零像素糊、零偏移 `(+0, +0)`、零冷暖漂移、零拼接缝，与 1:1 RPG 像素角色完美融合。**

---

## ✨ Live Proof: 3D Orthographic Greybox → `5.25×` Hand-Pixeled Street

Hard architecture stays locked pixel-for-pixel at `(+0, +0)` on clean **cool-neutral grey architectural limestone albedo** (ready for real-time engine morning/sunset/night lighting!), while empty circular stone tree pits receive crisp `1:1` hand-pixeled 2.5D Y-sorted trees with `1px` dark structural outlines (`#241d22`):

![3D Greybox to 5.25x Hand-Pixeled Isometric Street Wipe](./samples/demo_scene_greybox_to_pixel.gif)

![3D Greybox vs 5.25x Hand-Pixeled Full Split Comparison](./samples/scene_greybox_to_pixel.png)

---

## 🔥 What's New in V6.2 (6 Studio-Verified Upgrades)

1. **Start Small First (`640×360` 9-Tile Starter Ladder)**: Always start with a fast `640×360` (`3×3` = `9` tiles, ~3–5 min) mini-scene to lock your `C0` style swatch, `1px` ink weight, and cool-grey albedo before scaling up to `960×540` (`24` tiles), `1280×720` (`42` tiles), or multi-zone streets.
2. **Pure-Python V6.2 Domino & Seam-Bridge Toolchain**: Ships `scripts/domino_v52.py` (DP minimum-energy `restitch`, V5.2 `bridge-guide`/`bridge-apply`, `scan-seams`, `lock-master --chmod-readonly`), `scripts/atomic_domino.py` (`fcntl.flock` race-free concurrency), `scripts/water_25d_utils.py`, `scripts/qa_scene_audit.py`, and `scripts/threejs_7pass_template.html`.
3. **Route A No-Tree 3D Greybox + `1:1` `2.5D` Tree Sprites**: Keeps 3D greyboxes tree-free (`canopy_px == 0`, empty circular stone soil pits only — eliminating blurry AI painterly trees!) so crisp `1:1` hand-pixeled 2.5D trees composite directly onto pit anchors with automatic `2×2` Bayer X-Ray occlusion.
4. **Mandatory Pre-Paint 3D Structural Audit Gate**: Enforces a read-only `200%` 6-panel zoom + mesh-collision + navigation audit BEFORE painting any tiles (catching clipping AC units, colliding signs/lamps, overhanging eaves, vertical wall walkability bugs, and preserving seeded `rand()` order across connected zones).
5. **Cool-Grey Ground Albedo & Anti-Domino Chromatic Drift (`R - B ≤ 18`)**: Keeps walkable stone paving clean cool-neutral grey (so real-time game lighting drives sunset/morning/rain cleanly), bans warm/amber prompt drift triggers, and automates cross-region `R-B` verification.
6. **Mandatory Post-Assembly Full-Map Audit + Multi-Zone `4-Lane` Wavefront**: `scripts/audit_map_completeness.py` automatically scans the entire assembled canvas after EVERY build or partial edit for tile seams, chromatic drift, missing newly added props, and leftover ghost remnants — paired with `192×720` cross-zone pixel-locking, `4-Lane` Even/Odd Wavefront parallelism, exact `30.0°` 2:1 orthographic camera, and overflow-safe `uint16 (R*256+B)` depth16 decoding.

---

## 🧩 3 Clean Production Modes (One Skill, Zero Conflicting Rules)

| Mode | Best For | Pipeline & CLI |
| :--- | :--- | :--- |
| **Mode A — 3D Greybox → `5.25×` Pixel Art** *(Recommended)* | Starter `640×360` mini-scenes, `960×540` / `1280×720` districts, and multi-zone connected towns (`32 ortho-px/m`) from Three.js / Blender / SketchUp | Pre-Paint 3D Audit → No-Tree Empty-Pit Greybox → `C0` Pilot Swatch → `atomic_domino.py` (Sequential or 4-Lane Even/Odd Wavefront) → DP `restitch` → `audit_map_completeness.py` |
| **Mode B — Pure-2D `5.25×` Worldview Reskin** | Transforming or rebuilding a `640×360` 2:1 isometric 2D scene into an original worldview with **zero 3D modeling** | Worldview De-Anchoring Shell → `3×3` Chain-Locked `256×144` Domino Tiles → `300%` Seam & Completeness Audit (`scripts/domino_tile_tools.py`) |
| **Mode C — Zero-Re-Feed Lossless Prop Patching & `1:1` Micro-Fixes** | Upgrading furniture or polishing isolated micro-defects (signboards, clipped openings, climbing vines) on a frozen Read-Only master | Pure `5.25× Point` prop extraction (`scripts/asset_extractor_v2.py`, `MAE = 0.000000`) OR `200×200 → 1000×1000` `1:1` surgical micro-patches (`shift=(+0,+0)`, `outer_MAE < 2.0`) |

> **Works Everywhere (Dual-Channel Execution)**: Supports both **Auto Mode** (native built-in Nano Banana image generation in **Antigravity** with zero API key needed, or async API via `scripts/toapis_nb3.py`) **and Zero-API Web Relay / Multi-Agent Flow Mode** (your agent builds exact `1344×756` Domino Guides + copyable prompts, then runs extraction, `(+0, +0)` alignment, DP `restitch`, and full-map audits automatically). Tip: pass `--extract median` when committing JPEG outputs (`1344×756` `.jpg` from Antigravity or Gemini Web) for sharper `1px` outlines via phase-locked `3×3` core-median sampling.

---

## 🚀 Installation / 安装为 Agent Skill

Works with **Antigravity**, **Claude Code**, **Cursor**, **Codex**, or standalone CLI!

```bash
# Universal one-line install (Antigravity / Claude Code / Cursor / Codex)
npx skills add cayden970207/nb3-pixel-scene-craft

# Or Antigravity global skill
git clone https://github.com/cayden970207/nb3-pixel-scene-craft.git ~/.gemini/config/skills/nb3-pixel-scene-craft

# Or project-local (.agents/skills/)
git clone https://github.com/cayden970207/nb3-pixel-scene-craft.git ./.agents/skills/nb3-pixel-scene-craft
```

---

## 💬 Copy-Paste Agent Prompts

- **Start Small First *(Recommended First Test)***:  
  *“用 `nb3-pixel-scene-craft`（Mode A）先帮我做一个 `640×360`（9 块）的小场景测试（比如欧式转角咖啡馆/小广场）：先做 3D 结构体检，保持冷灰石板和空树坑，先出 `C0` 风格母版给我验收，通过后再铺满 9 块并跑全图扫缝与完整性审计。”*
- **Full Street / Multi-Zone City (4-Lane Wavefront)**:  
  *"Use `nb3-pixel-scene-craft` (Mode A, V6.2) to run a read-only 3D structural audit on my 1280x720 isometric street first, then paint it with cool-grey limestone pavers via `atomic_domino.py` (4-Lane Even/Odd Wavefront), run DP `restitch` and `audit_map_completeness.py`, and lock the final master read-only."*
- **Mode B (Pure-2D Worldview Reskin)**:  
  *"Use `nb3-pixel-scene-craft` (Mode B) to transform this 640x360 isometric layout into an Eastern Xianxia courtyard using 3x3 overlapping 5.25x Domino tiles and run the 300% seam audit."*
- **Mode C (Lossless Prop Upgrade / `1:1` Micro-Patch)**:  
  *"Use `nb3-pixel-scene-craft` (Mode C) to replace the awkward signboard and floating wall flowerpots on my Read-Only master via a 1:1 surgical patch (`shift=(+0,+0)`, `outer_MAE < 2.0`) without re-feeding the full map."*

---

## 🛠️ CLI Quickstart (V6.2 Pure-Python Toolchain)

Requires Python 3 (`pillow`, `numpy`, `scipy`) — zero ImageMagick needed for V6.2 Mode A! (Legacy `domino_pixel_pipeline.mjs` & Mode B `domino_tile_tools.py` also included.)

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

---

## 📁 Repository Structure

```text
nb3-pixel-scene-craft/
├── SKILL.md                                      # V6.2 Unified 3-mode Agent Skill runbook & guardrails
├── README.md                                     # Bilingual visual tour & quickstart
├── LICENSE                                       # CC0-1.0 (samples) + MIT (scripts/docs)
├── references/
│   ├── v62-studio-production-gates.md            # V6.2 6-pillar studio playbook & Start-Small scale ladder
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
    ├── demo_scene_greybox_to_pixel.gif           # Animated 3D Greybox -> 5.25x Pixel Art wipe
    └── scene_greybox_to_pixel.png                # Full 1280x720 50/50 split comparison
```

---

## ☕ Complete the Pipeline with Pixel Barista

- 🎭 **Characters & Animations**: [`nb3-pixel-character-craft`](https://github.com/cayden970207/nb3-pixel-character-craft) (`iso8` / `topdown4` / `side2` + 14 NPC actions)
- 🌊 **Living Water & 2.5D Playable Layers**: [`pixel-water-and-25d-layers`](https://github.com/cayden970207/pixel-water-and-25d-layers) (Godot 4 & Web Canvas2D water shaders + walk/depth maps)
- ☕ **Full Collection Index**: [`pixel-barista`](https://github.com/cayden970207/pixel-barista)

## 📜 License
- **`samples/`**: **CC0 1.0 Universal (Public Domain)**
- **`scripts/`, `references/`, `*.md`**: **MIT License**

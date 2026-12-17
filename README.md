# 🏛️ Nano Banana 3 Pixel Scene Craft (`nb3-pixel-scene-craft`)

> **Part of the [☕ Pixel Barista](https://github.com/cayden970207/pixel-barista) curated pixel-art game craft collection.**  
> **Turn 3D Orthographic Greyboxes or 2D Layouts into Razor-Sharp `5.25×` Hand-Pixeled `2:1` Isometric Game Scenes — Zero `2.1×` Pixel Soup, Zero Shift `(+0, +0)`, Zero Tile Seams, Unified `1px` Espresso-Plum Ink.**  
> **将 3D 正交灰模或 2D 构图重铸为工作室级 `5.25×` 等距手绘像素场景：零像素糊、零偏移 `(+0, +0)`、零拼接缝，与 1:1 RPG 像素角色完美融合。**

---

## ✨ Live Proof: 3D Orthographic Greybox → `5.25×` Hand-Pixeled Street

Hard architectural surfaces stay locked pixel-for-pixel at `(+0, +0)` while rigid 3D foliage is unbound into lush, airy hand-pixeled canopies with unified `1px` dark espresso-plum structural outlines (`#2a1b24`):

![3D Greybox to 5.25x Hand-Pixeled Isometric Street Wipe](./samples/demo_scene_greybox_to_pixel.gif)

![3D Greybox vs 5.25x Hand-Pixeled Full Split Comparison](./samples/scene_greybox_to_pixel.png)

---

## 🧩 3 Clean Production Modes (One Skill, Zero Conflicting Rules)

| Mode | Best For | Pipeline & CLI |
| :--- | :--- | :--- |
| **Mode A — 3D Greybox → `5.25×` Pixel Art** *(Recommended)* | Brand-new worlds, multi-screen hubs (`960×540` / `1280×720` @ `32 ortho-px/m`), cutaway interiors from Blender / Three.js / SketchUp | Anti-Shoebox audit → Storybook Color Blockout → `C0` Master Swatch (`256×144`) → Overlapping Hybrid Domino Reforge (`scripts/domino_pixel_pipeline.mjs`) |
| **Mode B — Pure-2D `5.25×` Worldview Reskin** | Transforming or rebuilding a `640×360` 2:1 isometric 2D scene into an original worldview with **zero 3D modeling** | Worldview De-Anchoring Shell → `3×3` Chain-Locked `256×144` Domino Tiles → `300%` 4-Junction Seam Audit (`scripts/domino_tile_tools.py`) |
| **Mode C — Zero-Re-Feed Lossless Prop Patching** | Upgrading/replacing furniture or fixing local details on an existing Read-Only master map without blurring floors | Pure `5.25× Point` block-locked in-context paint → V2 3-Pass Semantic Extract → tight binary-alpha lossless layers (`alpha ∈ {0, 255}`, `MAE = 0.000000`) |

> **Works Everywhere (Dual-Channel Execution)**: Supports both **Auto Mode** (agent built-in NB3 image tool or async API via `scripts/toapis_nb3.py`) **and Zero-API Web Relay Mode** (your agent builds exact `1344×756` Hybrid Domino Guides + copyable prompts for Gemini / AI Studio / Flow web, then runs `Box` extraction, `(+0, +0)` shift verification, and compositing automatically).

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

- **Mode A (3D Greybox → `5.25×` Pixel Scene)**:  
  *“用 `nb3-pixel-scene-craft`（Mode A）把我的 2:1 正交 3D 灰模做成 5.25× 多米诺手绘像素场景，先生成 `C0` 风格母版给我验收，通过后再跑全图九宫格。”*
- **Mode B (Pure-2D Worldview Reskin)**:  
  *"Use `nb3-pixel-scene-craft` (Mode B) to transform this 640x360 isometric layout into an Eastern Xianxia courtyard using 3x3 overlapping 5.25x Domino tiles and run the 300% seam audit."*
- **Mode C (Lossless Prop Upgrade)**:  
  *"Use `nb3-pixel-scene-craft` (Mode C) to upgrade the cafe counter and tables in my Read-Only master map via pure 5.25x Point guides and export binary-alpha lossless patches with MAE = 0.000000."*

---

## 🛠️ CLI Quickstart

Requires [ImageMagick (`magick`)](https://imagemagick.org/) plus Node.js (Mode A/C) or Python 3 (Mode B):

```bash
# Mode A — Initialize Domino workspace from your 1344x756 3D greybox / color blockout
node scripts/domino_pixel_pipeline.mjs init --guide my_scene/color_blockout.png --out my_scene/work_domino

# Build center Master Swatch guide C0 (256x144 -> 1344x756)
node scripts/domino_pixel_pipeline.mjs guide C0 --out my_scene/work_domino

# Commit raw NB3 output (auto Box-downsamples, checks (+0,+0) shift & MAE, composites safely)
node scripts/domino_pixel_pipeline.mjs commit C0 my_scene/raw/c0_nb3.png --out my_scene/work_domino

# Run mandatory 300% 4-junction seam audit
node scripts/domino_pixel_pipeline.mjs seam-audit --out my_scene/work_domino
```

---

## 📁 Repository Structure

```text
nb3-pixel-scene-craft/
├── SKILL.md                                      # Unified 3-mode Agent Skill runbook & guardrails
├── README.md                                     # Bilingual visual tour & quickstart
├── LICENSE                                       # CC0-1.0 (samples) + MIT (scripts/docs)
├── references/
│   ├── mode-greybox-prompts.md                   # Stage 1–4 NB3 prompts for 3D greybox scenes
│   ├── mode-pure2d-prompts.md                    # Pure-2D worldview de-anchoring & 3x3 Domino prompts
│   ├── anti-shoebox-and-scale.md                 # 5 Anti-Shoebox rules & world scale spec (Tier S–XL)
│   ├── blender-greybox-handoff.md                # 6-rule 3D/Blender export handoff checklist
│   └── lossless-525x-reforge-and-extract.md      # Mode C zero-re-feed V2 3-pass extract playbook
├── scripts/
│   ├── domino_pixel_pipeline.mjs                 # Mode A/C Node.js + ImageMagick Domino pipeline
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

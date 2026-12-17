# Mode B Prompt Templates — Pure-2D `5.25×` Domino Scene Craft

## 1. Phase 1 — Step 1 Worldview De-Anchoring Shell (Exterior)
Inputs:
- `Image 1`: Reference layout (`640×360` upscaled `Point` to `1344×756`).
- `Image 2`: Finished target-worldview benchmark (`1920×1080` or `1344×756`).

```text
Transform Image 1 (a 2:1 isometric 640x360 pixel-art scene) into a 100% AUTHENTIC
<TARGET WORLDVIEW & SCENE NAME>, completely removing ALL source-culture cliches
(ZERO <list every source element to purge>, ZERO humans/NPCs/animals, ZERO weather
overlays/UI) and matching the EXACT palette, roofs, stonework, ground foliage,
and 640x360 hand-pixeled studio craft of Image 2.

STRICT SPATIAL LAYOUT (preserve Image 1's exact 2:1 isometric camera angle &
walkable path flow) WITH 100% <TARGET WORLDVIEW> REDESIGN:
1. REMOVE ALL CHARACTERS COMPLETELY.
2. OVERALL GROUND & WATER PALETTE LOCKED TO IMAGE 2.
3. ZONE-BY-ZONE REPLACEMENT:
   - <Main Architecture>: <exact authentic replacement>
   - <Boundaries / Fences / Paving>: <exact authentic replacement>
   - <Hero Props & Flora>: <exact authentic replacement>
   - <Surrounding Woods / Water>: <exact authentic replacement>

STYLE LOCK:
- Authentic 640x360 hand-pixeled 2:1 isometric craft (crisp 1px dark structural
  outlines, clean 3-4 tone flat pixel shading, zero painterly blur, zero UI/text/borders).
- Output at 16:9.
```

## 2. Phase 1 — Step 1 Empty Architectural Shell (Interior — Zero-Wipe)
Use for cutaway interiors so native sunlit/shaded floors survive untouched:
```text
Convert Image 1 into an EMPTY <TARGET WORLDVIEW> cutaway architectural interior shell
matching Image 2's palette, timber walls, wainscoting, and exterior roofs. REMOVE 100%
OF FURNITURE, RUGS, PROPS, AND CHARACTERS from the interior rooms, leaving the bare
sunlit/shaded floorboards (including diagonal sunbeams and wall cast shadows) completely
clean, flat, and intact. Preserve exact 2:1 isometric wall geometry, arches, and
floorboard perspective at (+0, +0).
```

## 3. Phase 2 — `5.25×` Domino Tile Reforge (Single-Edge or L-Shaped Double-Edge)
Inputs:
- `Image 1`: Hybrid Domino Guide (`1344×756` = `Point` on finished `5.25×` overlap + `Mitchell` smooth on unfinished `2.1×` shell).
- `Image 2`: `5.25× Point` Craft Twin (`256×144 → 1344×756`) matching the tile's primary material (roofs, stonework, water/lotus, pine/bamboo, or interior furniture).

```text
Re-pixelize Image 1 into razor-sharp, hand-pixeled 2:1 isometric pixel art on an EXACT
256x144 logical pixel grid (5.25x nearest-neighbor scale), matching the EXACT pixel block
size, crisp 1px dark structural outlines, and material craft of Image 2.

STRICT DOMINO ANCHOR & ZERO-SHIFT RULES:
1. ZERO SHIFT / ZERO ZOOM / (+0, +0) LOCK: The <describe finished overlap band:
   e.g. "top 25% AND rightmost 28%"> of Image 1 is ALREADY finished 5.25x pixel art —
   PRESERVE its exact pixels, alignment, and ground/stone/water palette seamlessly so
   there is ZERO seam when composited back at (+0, +0).
2. ULTRA-CRISP 5.25x DETAILS TO FORGE:
   - <Bulleted list of every architectural element, prop, texture, and plant>
   - Keep ground/grass/stone/water hues 100% consistent across tile borders (ZERO
     color shift or horizontal seam!).
   - ZERO characters, ZERO text/UI, ZERO painterly blur.
```

## 4. Phase 2 (Interiors) — Direct-at-`5.25×` Prop Birth Pass
When furnishing an empty interior shell:
- Include already-furnished adjacent `5.25×` props inside the overlap zone as Domino Anchors.
- Instruct NB3 to birth the new zone's furniture/props directly onto the native sunlit/shaded floor at `5.25×` with proper `2:1` isometric footprints and `1–2px` grounded contact shadows, without repainting surrounding walls or open floor.

## 5. Phase 3 — Pure-Pixel Zero-Prop-Touch Floor / Grass Harmonization
When only lighting or grass hue needs unification across a tile seam (no new geometry needed):
- Never use rectangular bounding boxes around props (creates square color halos).
- Use 4-connected BFS flood-fill starting from verified ground seed pixels, stopped strictly by 1px dark prop outlines (`(r+g+b)//3 < 58`) and strict target-hue discriminants.
- Mathematically verify `0` prop pixels modified, then inspect at `300%`.

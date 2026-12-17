# Mode A Prompt Templates — 3D Greybox → `5.25×` Pixel Scene (NB3)

## Template 1 — Stage 1: Raw 3D Greybox → Storybook Hue-Shifted Color Blockout
Use ONLY when the input greybox is neutral untextured clay or has dull/muddy colors.
- `Image 1`: Normalized `1344×756` 3D orthographic greybox.
- Optional `Image 2`: Existing project Master Swatch (for palette lock on Scene 2+ or interiors).

```text
Paint over Image 1 in place as a clean, vibrant storybook 2:1 isometric color blockout
(NOT pixel art yet, NOT photorealistic 3D, ZERO muddy AI grey/brown diorama colors).
Strictly preserve 100% of Image 1's orthographic camera, crop, wall heights, archways,
recesses, stairs, windows, doorways, furniture footprints, and wide walking routes at (+0, +0).

COLOR & LIGHTING DIRECTION (Grounded Sunlit Storybook Palette):
- Upper-left low morning daylight casting crisp, bold diagonal cool lavender-indigo
  cast shadows (ZERO dirty grey/black shadows or heavy 3D ambient occlusion).
- Grounded dark anchors so sunlit highlights pop: <e.g., deep heritage teal-jade
  timber/wainscoting, warm terracotta-sienna brick, deep caramel-walnut wood,
  deep indigo-slate cast iron, warm buttercream limestone moldings/pilasters, warm brass
  lamp accents, warm sunlit flagstones / honey-oak floorboards>.
- Keep surfaces clean and readable in flat-to-simple color zones; soften rigid CAD edges
  only with subtle organic foliage/flower clusters in planters and window boxes.
- Do NOT add extra clutter or small storytelling props yet.
- ZERO people, ZERO cars (unless in greybox), ZERO UI, ZERO readable text or lettering anywhere.
Output aspect ratio 16:9.
```

---

## Template 2 — Stage 2: `256×144` (`5.25×`) Master Style Swatch (`C0`)
- `Image 1`: `guide_C0_1344x756.png` (center multi-material `256×144` crop upscaled `Mitchell` to `1344×756`).
- `Image 2`:
  - *World's first scene*: `5.25× Point` hand-pixeled craft swatch (strictly for 1px ink & brushwork; zero geometry copied).
  - *Scene 2+ / Interior*: Project's own locked `master_swatch_5.25x_point.png`.

```text
Transform Image 1 into an ultra-crisp, hand-pixeled 2:1 isometric cozy pixel-art master
style swatch on an EXACT 256x144 logical pixel grid (chunky 5x5 square nearest-neighbor
pixel blocks across 1344x756), STRICTLY matching the exact pixel block size, unified
1-pixel dark espresso-plum structural outlines (#2a1b24), luminous grounded storybook
palette, and material brushwork of Image 2 — while keeping 100% of Image 1's original
architecture, layout, and colors at (+0, +0).

STRICT ANTI-AI & HAND-PIXELED STUDIO CRAFT RULES:
1. ZERO SHIFT ON HARD SURFACES / FREE ORGANIC FOLIAGE:
   - Lock (+0, +0) geometry on all walls, arches, stairs, counters, doors, windows, and pots:
     <List exact architectural landmarks, furniture, doors, windows, and exterior continuity cues>
   - UNLOCK silhouettes on trees, potted plants, window boxes, and vines: replace any rigid
     3D spherical/conical foliage with airy, asymmetric, overhanging hand-pixeled leaf clusters
     and trailing stems that drape naturally past pot/box rims.
2. TRUE HAND-PIXELED STUDIO CRAFT (MATCHING IMAGE 2):
   - Unified 1px Dark Espresso-Plum Structural Ink (#2a1b24 / #32202a): give EVERY architectural
     edge, cutaway stone cap, brick arch, pillar, counter rim, hanging lamp, display frame,
     chair, and pot a crisp, consistent 1px dark espresso-plum structural outline so the scene
     harmonizes seamlessly with 1:1 outlined RPG character sprites! Walkable flagstones and
     floorboards keep delicate low-contrast seams (NO harsh outlines on walking ground).
   - Chiseled Cutaway Caps & Tactile Aged Walls (ZERO flat blank paint planes!): replace
     smooth 3D cutaway wall caps with chiseled limestone blocks or dark-outlined timber beams;
     give interior walls mottled aged plaster, exposed weathered brick courses, grounded dark
     wood baseboards, and crisp dark ambient occlusion shadow pixels in every corner.
   - Hard 3-4 Tone Pixel Clusters (ZERO smooth 24-bit 3D gradients!): shade brass lamps, wood,
     brick, and stone using 3-4 crisp stepped color clusters; avoid foggy translucent glass
     haze (use crisp 1px diagonal pale-cream glass reflection streaks over clean plants/props).
   - Rich Grounded Value Hierarchy: deeper caramel-chestnut wood floors & rich dark anchors
     (deep teal, walnut, indigo-slate iron) so warm brass/amber lights and characters pop
     (ZERO washed-out pastel floors, ZERO muddy AI grey).
   - ONE STRICT 256x144 LOGICAL GRID: bold square 5x5 pixel blocks, zero anti-aliasing,
     zero blur, zero AI plastic sheen.
- ZERO people, ZERO readable text or UI. Output aspect ratio 16:9.
```

---

## Template 3 — Stage 3: `5.25×` Overlapping Hybrid Domino Tile Reforge (`T1`–`T8`)
- `Image 1`: `guide_<TILE>_1344x756.png` (`Point` on finished `5.25×` overlap + `Mitchell` on unfinished guide).
- `Image 2`: Project's locked `master_swatch_5.25x_point.png`.

```text
Re-pixelize Image 1 (Hybrid Domino Guide) into razor-sharp, hand-pixeled 2:1 isometric
cozy pixel art on an EXACT 256x144 logical pixel grid (chunky 5x5 square nearest-neighbor
pixel blocks across 1344x756), matching the EXACT pixel block size, unified 1px dark
espresso-plum structural outlines, grounded vintage storybook palette, and lighting craft
of Image 2 (our finished Master Style Swatch).

STRICT DOMINO ANCHOR & ZERO-SHIFT RULES:
1. ZERO SHIFT / ZERO ZOOM / (+0, +0) LOCK: The <describe exact anchor band: e.g.
   "bottom 25%" or "L-shaped left 25% AND bottom 25%"> of Image 1 is ALREADY finished
   5.25x pixel art — PRESERVE its exact pixels, alignment, and ground/wall palette
   seamlessly so there is ZERO seam when composited back at (+0, +0).
2. ULTRA-CRISP 5.25x HAND-PIXELED DETAILS TO FORGE in the unfinished zone:
   - <Bulleted list of every architectural surface, foliage canopy, cobble/flagstone
     course, prop, window reflection, and cast shadow in the unfinished region>
   - Keep ground/floor/wall hues 100% consistent across tile borders (ZERO color bands!).
   - Replace any smooth 3D spheres/trees with sculpted 3-tone hand-pixeled leaf clusters.
   - ZERO people, ZERO readable text/UI, ZERO blur or smooth 3D gradients.
Output aspect ratio 16:9.
```

---

## Template 4 — Stage 4A: Environmental Storytelling Pass (Single-Image Input)
- `Image 1` ONLY: `256×144` focus zone cropped from finished master and upscaled `Point` to `1344×756`.

```text
Keep the existing hand-pixeled 2:1 isometric scene 100% intact at (+0, +0) on the exact
same 256x144 logical pixel grid (chunky 5x5 square pixel blocks). Add ONLY a few subtle,
connected signs of an activity that just took place here, chosen naturally from the
location's purpose: <e.g., steaming ceramic latte cup and croissant on a saucer, folded
notebook, canvas tote leaning on a chair leg, 2-3 fallen flower petals>. Use existing
surfaces and leave all walking routes clear. Preserve 100% of the architecture, furniture,
camera, pixel scale, 1px structural outlines, light, and palette unchanged. Strictly ZERO
people, ZERO new signs, ZERO readable text or logos. Output aspect ratio 16:9.
```

---

## Template 5 — Stage 4B: Surgical Local Precision Fix
- `Image 1`: `256×144` crop around the defect (`Point` → `1344×756`, keeping nearby architectural anchors visible).
- `Image 2`: Project's Master Swatch OR a `256×144` `Point` crop of the matching sibling asset from the same scene.

```text
Edit ONLY <exact target element, e.g., "the glass lantern head of the right-edge
cast-iron streetlamp"> in Image 1 so that it matches the exact <desired fix / sibling
asset craft in Image 2> on the same strict 256x144 logical pixel grid. STRICT (+0, +0)
ZERO-SHIFT LOCK: keep 100% of the rest of Image 1 (surrounding walls, paving, shadows,
camera, pixel grid, and palette) completely identical and untouched. ZERO people, ZERO
text, ZERO blur. Output aspect ratio 16:9.
```

---

## Template 6 — Stage 4C: Organic Foliage Unbinding & Anti-Clone Diversification
- `Image 1` ONLY: `256×144` focus zone cropped from finished master (`Point` → `1344×756`).

```text
Perform a surgical pixel-art upgrade on Image 1 on the EXACT same 256x144 logical pixel grid
(chunky 5x5 square pixel blocks, unified 1px dark espresso-plum structural outlines, hard 3-4
tone pixel clusters — ZERO smooth 3D gradients, ZERO blur). Keep ALL walls, chairs, table
rims, iron pedestals, pots/planter bases, and flooring locked pixel-for-pixel at (+0, +0).

1. UNBIND RIGID 3D FOLIAGE: Keep the pot/planter base locked at (+0, +0), but completely free
   the stiff geometric tree/plant foliage into lush, asymmetric, overhanging hand-pixeled leaf
   clusters, breezy foliage gaps, and trailing vines draping over the rim.
2. BREAK CLONED TABLETOPS / PROPS: Eliminate repetitive identical tabletops and cloned pots
   by varying each surface naturally (e.g., gingham linen cloth + open book & pastry; folded
   newspaper + espresso + single flower bud vase; woven mat + ceramic cup & brass bowl).
3. ATMOSPHERIC LIGHT SHAFTS: Add crisp stepped warm sunlight bands/window-pane dapples or
   warm pendant lamp highlights where appropriate, preserving 100% crisp pixel clusters.

STRICT (+0, +0) LOCK on all surrounding architecture and untouched props. ZERO people, ZERO
readable text or UI. Output aspect ratio 16:9.
```

---
name: modeling-ai-generation
title: "AI 3D Model Generator: Text and Image to 3D"
description: "Generates 3D models from text or images with Meshy, Tripo, Rodin or Hunyuan3D, then cleans them for render, game or print. Use for text-to-3D, image-to-3D."
license: Apache-2.0
compatibility: "Requires: uv, python3 and network access; a hosted generation service account with credits. Blender for baking and retopology. macOS/Linux."
capabilities: model-gen
rules:
  - match((?i)\b(text|image|photo|picture)[- ]?to[- ]?3d\b)
  - match((?i)\b(meshy|tripo(\s?ai)?|hunyuan\s?3d|hyper3d)\b|\brodin\b.{0,40}\b(3d|mesh|glb|generat\w*|gen-?2)\b|\b(3d|mesh|glb|generat\w*)\b.{0,40}\brodin\b)
  - match((?i)\bai[- ](generated\s+)?3d\b|\bai[- ]generated\b.{0,25}\b(mesh|3d|glb|asset)s?\b)
  - match((?i)\b(generate|create|make|turn|convert)\b.{0,30}\b(3d (model|asset|mesh|object)|glb)\b.{0,30}\b(from|out of)\b.{0,25}\b(text|prompt|photo|picture|image|screenshot)\b)
  - match((?i)\b(clean\s?up|clean|decimate|retopolog\w+|retopo|repair|fix|reduce)\b.{0,50}\b(photogrammetry|3d scans?|scanned mesh|ai[- ]generated|generated (glb|mesh|model))\b|\b(photogrammetry|3d scans?|scanned mesh|ai[- ]generated (glb|mesh|model))\b.{0,40}\b(clean\s?up|decimat\w+|retopolog\w+|too many (polys|polygons|triangles))\b)
---

## Overview

AI generators (Meshy, Tripo, Hyper3D Rodin, Hunyuan3D, TRELLIS.2) turn a text prompt or images into a textured mesh. They suit organic and decorative shapes, concept assets and background props. They give no true dimensions, no guaranteed solid and no clean edge flow. This skill covers when to generate, how to spend credits, what to do with the file afterwards, and which licence terms to check. Photogrammetry and 3D scans share the cleanup path. Work in ./model-out/<slug>/ and keep the downloaded file untouched in original/.

## Mental model

A generator returns a plausible surface, not a design. Four things are unknown until measured: scale, solidity, triangle count and texture size. Each use (render, game, web, print) pins a different one. So: fix the use first, set generation options from it, make one candidate, measure it, and only then spend more credits. Credits cost money and files expire, so download at once.

## Rules

### Generate or model by code

| Need | Route |
|---|---|
| Exact dimensions, mating parts, holes, threads, text | Model by code |
| One part in many sizes | Model by code with parameters |
| Creature, plant, sculptural prop, set dressing, concept look | Generate |
| Organic body with a mechanical interface (figure with a 12 mm peg hole) | Generate the body, model the interface by code, join them |

If the use is unknown, ask which of render, game, web or print it is before generating.

### Inputs

- Text: one object, its shape and material, no scene. Meshy takes up to 800 characters. For a character to be rigged, ask for an A-pose or T-pose.
- Image: one object fully in frame, plain background, even light, no cast shadow, three-quarter view. Meshy accepts JPG, JPEG, PNG or WebP up to 20 MB, at least 32 px per side. Where the service takes several views (front, side, back), give them: the unseen sides are then not guessed.
- A reference image you do not own can block commercial use of the result (Meshy help).
- Write ./model-out/<slug>/generation.md with prompt, source images, service, model version, plan, date and task id. Licence checks and re-runs need it.

### Options that change the result

Defaults are not game-ready. Meshy (docs read 2026-12-21): remesh is off, PBR maps (metallic, roughness, normal) are off, output is triangles, texture is 2K. Ask for each option explicitly; the tool lists what it offers.

| Service | Facts that matter |
|---|---|
| Meshy | Remesh target 100 to 300,000 triangles (default 30,000); a decimation level of 1 to 4 overrides the target. Quad topology only on the smart-topology models, 100 to 15,000 quads; the other models give triangles only. Texture 2K, 4K or 8K. Default exports are GLB, OBJ, FBX, STL, USDZ; 3MF is available. Auto-size is off by default; when on, the origin sits at the base. |
| Tripo | Leaving the face limit unset gives adaptive topology. Suggested: 50,000 to 100,000 for game-ready, 10,000 to 50,000 for web or mobile, and not below 20,000 on v3.0 and later. Smart low-poly fixes 500 to 20,000 triangles (500 to 10,000 quads). Quad output forces FBX. PBR is on by default. Leave export orientation unset when you post-process: a wrong value raises no error. |
| Hyper3D Rodin | Hosted tool returns a GLB link; billing goes to the workspace picked at sign-in. Choose the billing workspace before confirming. |
| TRELLIS.2, Hunyuan3D | Self-hosted weights. TRELLIS.2 needs an NVIDIA GPU with at least 24 GB. |

Triangle budget by use (vendor guidance, a starting point; test in the target): web or mobile 10,000 to 50,000; desktop game 50,000 to 100,000; still render up to 300,000; print: count does not matter, solidity does. Texture memory: 2048 x 2048 RGBA is 16 MiB, 4096 x 4096 is 64 MiB uncompressed. Ask for 2K unless the camera gets close.

Ask the service for the target triangle count at generation. Its texture is then made for the final topology, and you avoid the lossy step below.

### Cost approval

Before any paid call, tell the user the service, model, task type, credits and number of tasks, and wait for a yes. Meshy credits (pricing page read 2026-12-21; recheck): text or image to 3D costs, mesh-only / 2K / 4K / 8K: meshy-7.5 (the current "latest"), meshy-7.1 and meshy-6 (deprecated, retires 2027-01-28) 20 / 30 / 30 / 35; meshy-6-lite, meshy-t2 and meshy-t2.5 5 / 15 / 15 / 20; meshy-t3-preview 10 / 20 / 20 / 25. Surcharges: +5 for ultra geometry (not on meshy-6), +10 for the low-poly add-on (meshy-7.5 only). Remesh and UV unwrap cost 5 each, rigging 5. Failed tasks are refunded. Model names change often: confirm the model and its price in the service before asking for approval. The Meshy API key route needs a paid plan. The connected Meshy service accepts sign-in on any plan, free included, and its generations spend credits from the same balance. Generate one candidate, show it, and spend on variants only after the user picks a direction.

### Download at once

Through the Meshy API, files are kept 3 days (14 on a Studio team) and signed links expire 3 days after the task finishes. Links from the connected Meshy service also expire, with no period stated, and models made there are kept like web app models. For Tripo and Rodin, check the current retention in their docs. Download the GLB and the source images into original/ the same session, and confirm the file opens.

### Cleanup

Run the same steps for AI output and scans. Save the two scripts below in the slug folder. Python needs scipy for splitting components; without it trimesh stops with "no graph engines available".

```bash
PY="uv run --with trimesh==5.2.5 --with scipy==1.18.1 --with fast-simplification==0.2.0 python3 -I"
```

check.py, which prints the numbers:

```python
import sys, trimesh
m = trimesh.load(sys.argv[1], force="mesh")
parts = m.split(only_watertight=False)
print("triangles", len(m.faces), "components", len(parts), "largest", max(len(p.faces) for p in parts))
print("extents", m.extents.round(4).tolist(), "min corner", m.bounds[0].round(4).tolist())
print("watertight", m.is_watertight, "winding_ok", m.is_winding_consistent)
print("volume", round(float(m.volume), 6) if m.is_watertight else "n/a")
print("visual", m.visual.kind)
```

clean.py, which keeps the largest piece, scales to a real height, stands it on the origin and decimates:

```python
import sys, trimesh
src, dst, height, faces = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
m = trimesh.load(src, force="mesh")
m = max(m.split(only_watertight=False), key=lambda p: len(p.faces))
m.apply_scale(height / m.extents[1])
m.apply_translation([-m.centroid[0], -m.bounds[0][1], -m.centroid[2]])
m = m.simplify_quadric_decimation(face_count=faces)
m.export(dst)
```

Run, then check again:

```bash
$PY check.py original/model.glb
$PY clean.py original/model.glb work/model.glb 1.8 20000
$PY check.py work/model.glb
```

clean.py takes the height axis as Y (glTF); use extents[2] and bounds[0][2] for a Z-up file.

1. Measure first. Read the check output before changing anything.
2. Remove floating pieces and scan background planes. Keep several components only when the parts are intended.
3. Scale and orient. Generators return arbitrary units and scans have none. Set one real dimension (the user's, or a known object in the scan). glTF is Y-up in metres; Blender and most CAD are Z-up; print files are in millimetres.
4. Reduce triangles. Tested: the decimation in clean.py drops the texture (visual goes from texture to None). To keep the look, bake base colour and normal from the original onto the reduced mesh in Blender headless, or regenerate with the target count set at the service.
5. Retopologise only for animation, subdivision or clean edge flow: use the service's quad or smart-topology option, or Blender's quad remesh.
6. Print only: the mesh must be watertight, one solid, with walls above the printer's minimum (FDM guides: 0.8 mm non-structural, 1.2 to 2 mm functional), in millimetres. Repair holes and winding, then recheck. A scan or generated shell that cannot be made watertight is regenerated or rebuilt by code.
7. Verify with numbers and with eyes: run check.py on the result, render front, side, top and three-quarter views, and open the images. Numbers miss bad textures and renders miss open edges.

### Fit by use

| Use | Gate |
|---|---|
| Render | Texture holds up at the camera distance; no lighting or shadows painted into the colour map |
| Game | Triangle budget met, one scale test against a 1 m cube, pivot at the base, normal map convention matches the engine (Unreal reads DirectX, -Y; glTF, Unity and Godot 4 read OpenGL, +Y) |
| Web | GLB with textures at 2K or less, then compress it with glTF tooling |
| Print | Step 6 above, then a test print at small scale |

### Licence and usage terms

Terms differ by plan and change; read the live terms before commercial use and record the plan at generation time. This is not legal advice.

| Service | What was read |
|---|---|
| Meshy | Free plan: CC BY 4.0, commercial use allowed with credit (the help page suggests "Model created with [Meshy]" and a link to the licence). Paid plans: private, you own the output, unless you publish it to the Meshy community. Paid models stay private after cancelling; free-plan models can be switched to private after subscribing. API output is yours, API needs Pro or higher. |
| Hunyuan3D 2.1 | The licence's territory excludes the European Union, the United Kingdom and South Korea; use there is unlicensed. Above 1 million monthly active users a licence from Tencent is needed first. Output must not be used to improve another AI model. |
| TRELLIS.2 | Code and weights are MIT; some dependencies (nvdiffrast, nvdiffrec) carry their own licences. Output ownership is not addressed. |
| Tripo, Rodin | Not read. Read the service's current terms before commercial use, and report the plan the user is on. Until then treat the output as not cleared. |

A client contract can still demand originality warranties or AI disclosure. Do not prompt with trademarked characters or brands.

## Examples

Cost: "Make four dragon variants" becomes one textured Meshy generation at 30 credits, shown for a yes, then variants.

Route: "Phone stand with a 62 mm slot" is modelled by code, because a generator does not hold a stated dimension or promise a solid. A figurine on a base with a 12 mm peg hole is generated, then the hole is cut by code.

Cleanup: "Decimate the generated GLB and ship it" becomes check, clean, check, then a render of four views; the check shows the texture dropped, so the colour map is baked back before delivery.

## Checklist

- [ ] Use (render, game, web or print) stated before generating.
- [ ] Credits and count approved by the user before the first paid call.
- [ ] original/ holds the untouched download; generation.md holds prompt, model, plan, date.
- [ ] check.py output before and after cleanup is in the report: triangles, extents, watertight, texture.
- [ ] Real-world scale set from one measured dimension.
- [ ] Four-view render opened and looked at.
- [ ] Licence terms for the plan and region read, or marked unread.

## Live pages

Open the matching page before you quote credits, call the API or sell a generated model.

- Meshy API: https://docs.meshy.ai/en/api/v2/text-to-3d , https://docs.meshy.ai/en/api/pricing , https://docs.meshy.ai/en/api/v2/asset-retention
- Meshy licence: https://help.meshy.ai/en/articles/16102098-can-i-use-meshy-assets-commercially
- Tripo API: https://developers.tripo3d.ai/en/docs/generation-text-to-model/standard
- Hunyuan3D 2.1 licence: https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/main/LICENSE
- TRELLIS.2: https://github.com/microsoft/TRELLIS.2

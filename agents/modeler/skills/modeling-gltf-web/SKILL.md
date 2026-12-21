---
name: modeling-gltf-web
title: "GLB and glTF Web Delivery: Optimize for Web and AR"
description: "Optimize, compress and validate GLB and glTF files for web viewers and AR: texture and mesh compression, size budgets, USDZ for iPhone. Use before release."
license: Apache-2.0
compatibility: "Requires: Node.js 20+ with npx and network access to npm; uv for USDZ (installs Blender's bpy module); KTX-Software 4.4.0+ (the ktx command) only for KTX2 textures. macOS/Linux."
rules:
  - match((?i)\b(optimi[sz]\w*|compress\w*|shrink\w*|slim\w*|reduce|validat\w*|inspect\w*|prepar\w*|ship\w*)\b.{0,50}\b(glb|gltf)\b|\b(glb|gltf)\b.{0,50}\b(optimi[sz]\w*|compress\w*|shrink\w*|slim\w*|reduce|validat\w*|inspect\w*|prepar\w*|ship\w*)\b)
  - match((?i)\b(glb|gltf)\b.{0,50}\b(too (big|large|heavy)|file size|download size|loads? slowly|slow to load|draco|meshopt\w*|ktx2|validator|viewer|three\.?js|model-viewer)\b)
  - match((?i)\bdraco\b.{0,30}\b(compress\w*|decod\w*|loader|mesh)\b|\bmeshopt\w*\b|\bktx2\b|\bgltf-?transform\b|\bgltfpack\b|\buastc\b|\betc1s\b)
  - match((?i)\busdz\b|\bar quick look\b)
  - match((?i)\b(model-viewer|useGLTF|GLTFLoader|DRACOLoader|KTX2Loader)\b)
---

## Overview

A GLB is a glTF 2.0 model packed into one binary file. Exports from Blender, CAD converters and AI generators are correct but not small: one 2048-pixel PNG texture is about 12 MB in the file and about 22 MB of GPU memory. This skill turns such a file into a delivery file for a web viewer or AR, measures what changed, and states which decoders the client needs. The deliverable is the optimized file, the before and after numbers, and the loader setup.

## Mental model

A delivery file has three separate budgets: download bytes, GPU memory, and draw calls plus triangles. Each tool moves one of them.

| Action | Download | GPU memory | Draw calls, triangles |
|---|---|---|---|
| WebP, AVIF, JPEG textures | smaller | unchanged | unchanged |
| KTX2 textures | smaller | much smaller | unchanged |
| Meshopt (also quantizes to 16-bit) | smaller | smaller geometry | unchanged |
| Draco | smaller | unchanged | unchanged |
| Simplify | smaller | smaller | fewer triangles |
| Instance | smaller | smaller | fewer draw calls |
| Join | smaller | unchanged | fewer draw calls |

Inspect first, then fix the budget that is over. Keep the exported file untouched as the master and derive every output from it: lossy steps stack, and resize cannot read WebP or KTX2 at all.

## Rules

### Inspect before changing anything

`npx --yes @gltf-transform/cli@4.5.1 inspect model.glb` (Node 20+). Read the textures table (size is bytes in the file, gpuSize is the VRAM estimate), the meshes table (vertices, instances, primitives per mesh) and extensionsRequired (the decoders the client must have). Save the output next to the model as the before record.

Starting budgets, to tighten for phones:

| Target | Numbers |
|---|---|
| Android Scene Viewer (Google docs) | 10 MB recommended, validator errors above 15 MB; 100k triangles at most, 30k to 50k ideal; textures up to 2048x2048; up to 10 materials, one mesh per material; one UV set; morph targets and vertex colours raise errors; only the first animation plays. The page does not say whether Draco or KTX2 load, so test on a device. |
| Web first scene (Cinevva guide, no spec) | under 10 MB on the wire, 150 to 200 MB texture memory, draw calls in the low hundreds |
| iOS Quick Look | no published limits found; test on a device |

### One command, with the defaults that bite

`optimize` runs dedup, instance (5 or more copies), palette, flatten, join, weld, simplify, prune, texture re-encode (cap 2048) and Meshopt in one pass. In 4.5.1 all of these are on by default, and several change the model, not only its size:

- Simplify removes vertices up to an error of 0.0001 of mesh extent (a smooth 20,480-triangle sphere lost 922 triangles). Use `--simplify false` unless a triangle budget needs it.
- Flatten and join merge meshes, including named ones, which breaks parts the page looks up by name; the Cinevva guide also warns against them on rigged or animated parts. Use `--flatten false --join false` for rigged, animated or configurator models.
- Palette merges materials with few unique values into one texture, so those materials no longer exist individually. Use `--palette false` for those.
- `--texture-compress auto` re-encodes in the original format: no WebP, no KTX2.
- `--texture-size` and the resize only run when texture compression is not `false`.

Safe baseline for a named, possibly animated model:

```
npx --yes @gltf-transform/cli@4.5.1 optimize master.glb out.glb --simplify false --flatten false --join false --palette false --compress meshopt --texture-compress webp --texture-size 1024
```

For a triangle budget, run `weld`, then `simplify --ratio 0.5 --error 0.01` (error is a fraction of mesh radius), and look at the result; simplification needs welded vertices to work.

### Geometry compression

| | Meshopt | Draco |
|---|---|---|
| Extension | EXT_meshopt_compression | KHR_draco_mesh_compression |
| Compresses | geometry, morph targets, animation | geometry only |
| Decoder (three r188 files) | 29 KB, 7.7 KB gzipped | 286 KB wasm plus 59 KB JS, about 100 KB gzipped (glTF-only wasm build: 192 KB) |
| Gain from server gzip or brotli (measured below) | large: 262 to 118 KB | small: 89 to 69 KB |

One synthetic 81,920-triangle mesh, measured: 1,475 KB raw; Draco 89 KB; Meshopt 262 KB, 118 KB with brotli; quantize only 820 KB. Draco's file is smallest, but it saved 49 KB over Meshopt with brotli, less than its own 100 KB decoder: it pays off for large static meshes (scans, CAD tessellations) or several models sharing one decoder. Use Meshopt for animated, morph-target or small models. Measure both on the real file. `--compress quantize` needs no decoder and stores 16-bit attributes. Meshopt output carries the same 16-bit quantization (inspect: positions go from f32 to i16_norm), so its geometry memory is about half; Draco output inspects as f32.

### Texture compression

- Resize first: `resize --width 1024 --height 1024` shrinks PNG and JPEG textures, never enlarges, and cannot read WebP or KTX2. Most props need 1024; 2048 is the cap for Scene Viewer.
- WebP, AVIF and JPEG shrink the download only. Measured: a 2048x2048 PNG of 12.6 MB became a 2.87 MB WebP, and gpuSize stayed 22.37 MB.
- KTX2 stays compressed in VRAM, so it is the only format that fixes GPU memory. Two codecs: ETC1S for colour textures (quality 1 to 255), UASTC for normal, occlusion and metal-rough data. Never use ETC1S on normal maps. `optimize --texture-compress ktx2` does this split: UASTC level 4 with RDO for normal, occlusion and metal-rough slots, ETC1S quality 255 for the rest. Dimensions are rounded up to a multiple of 4 and mipmaps are generated.
- The KTX2 commands (`etc1s`, `uastc`, `optimize --texture-compress ktx2`) need the `ktx` binary from KTX-Software 4.4.0 or newer (the CLI source checks `ktx --version` and asks for "ktx" when it is missing). Older guides say `toktx`. Before choosing KTX2, run `ktx --version`; if the command is not found, install KTX-Software from its GitHub releases, or use WebP, which needs no extra binary. The encode commands themselves are untested here: run one on the real file and check the result with `inspect`.
- Each file needs its decoder on the client (below). Recompressing from a WebP or KTX2 output loses quality twice; always start from the master.

### Draw calls and scene structure

- dedup and prune are safe and always worth running. instance turns repeated meshes into GPU instances. join merges meshes that share a material; keep it off for animated and named parts.
- Count meshPrimitives in `inspect` after the change; it is the draw-call proxy. Fewer materials means fewer draw calls: atlas or palette textures when parts do not need individual materials.

### Validate and compare

`npx --yes @gltf-transform/cli@4.5.1 validate out.glb` runs the Khronos validator: exit code 1 on errors, 0 otherwise, warnings do not fail. It reports EXT_meshopt_compression as an unsupported-extension info item, so also validate the uncompressed master. Then compare `inspect` of master and output: bounding box and vertex count must match unless simplify ran, and texture count and mime types must be the ones intended. The validator and the numbers do not show what the model looks like. Load the output in the target viewer, look at it next to the master, and check scale, colours (black or washed-out textures mean a colour-space mistake) and missing parts.

### Loading in the client

Self-host the decoders from the same three.js version as the app (`node_modules/three/examples/jsm/libs/draco/gltf/`, `.../libs/basis/`, `.../libs/meshopt_decoder.module.js`) instead of trusting a CDN default.

```js
const loader = new GLTFLoader()
  .setDRACOLoader(new DRACOLoader().setDecoderPath('/draco/gltf/'))
  .setKTX2Loader(new KTX2Loader().setTranscoderPath('/basis/').detectSupport(renderer))
  .setMeshoptDecoder(MeshoptDecoder);
```

- three.js: KTX2Loader needs `detectSupport(renderer)` before the first load.
- React Three Fiber (drei): `useGLTF(url)` loads Draco from the Google CDN and enables Meshopt. Pass a path as the second argument for self-hosted Draco. There is no KTX2 option; attach a KTX2Loader through the fourth argument (`extendLoader`).
- model-viewer: Draco and KTX2 decoders load from a Google CDN by default. The Meshopt decoder is off by default and a Meshopt GLB will not load until `ModelViewerElement.meshoptDecoderLocation` is set (the docs example uses an unpinned jsDelivr URL; self-host it). The static properties `dracoDecoderLocation` and `ktx2TranscoderLocation` move the other two.

### USDZ for iOS AR Quick Look

Quick Look opens .usdz, not .glb. model-viewer takes the file in `ios-src`; without it model-viewer builds a USDZ in the browser when the AR button is pressed, and that generator does not support animation.

Converter choice: google/usd_from_gltf was archived in June 2024. Apple's `usdzconvert` is a separate download whose current status was not confirmed. The script below uses Blender's Python module, which imports glTF and writes a USDZ when the output extension is .usdz. Start from the uncompressed master, not the Draco, Meshopt or KTX2 output.

```
uv run --python 3.13 --with bpy==5.3.1 /absolute/path/to/glb_to_usdz.py master.glb out.usdz 2048
```

where the script `glb_to_usdz.py`, listed under Skill Resources (run by that absolute path), takes the input GLB, the output USDZ and an optional maximum texture size (256, 512, 1024, 2048 or 4096; default 2048). A test run on a one-cube GLB wrote a non-empty USDZ holding a .usdc file and the texture. Open the result with Quick Look on an iPhone or iPad and check scale against a real 1 m object and the material colours.

## Examples

Bad: `optimize shop-chair.glb out.glb` on a configurator where the page recolours the node named seat. Join and palette merge the named parts, and simplify moves the silhouette.
Good: the safe baseline above, then confirm the node names and material names in `inspect` output are the same as in the master.

Bad: "Converted textures to WebP, so GPU memory is down." Good: inspect shows gpuSize unchanged at 22.37 MB; only KTX2 lowers it.

Bad: Meshopt GLB shows nothing in model-viewer. Good: set `meshoptDecoderLocation` to a self-hosted decoder before the element loads the model, and read the browser console for decoder errors.

## Checklist

- [ ] Master kept; all outputs derived from it.
- [ ] Before and after `inspect` saved; the dominant budget (download, GPU memory, draw calls) identified.
- [ ] optimize run with explicit flags for simplify, flatten, join and palette, not the defaults.
- [ ] Texture format matches the goal: KTX2 for GPU memory (after `ktx --version` works), WebP for download.
- [ ] `validate` exits 0 on the master and on the output; Meshopt unsupported-extension info explained.
- [ ] Bounding box, vertex count and node and material names match the master (unless simplify was requested).
- [ ] Output opened in the target viewer and looked at next to the master.
- [ ] Decoder setup stated for the target client; decoders self-hosted at the same version.
- [ ] USDZ, when asked, built from the master and opened in Quick Look; if no iOS device is available, say it is unchecked.

## References

- glTF Transform CLI: https://gltf-transform.dev/cli
- Khronos glTF Validator: https://github.com/KhronosGroup/glTF-Validator
- three.js GLTFLoader: https://threejs.org/docs/pages/GLTFLoader.html
- drei useGLTF: https://drei.docs.pmnd.rs/loaders/gltf-use-gltf
- model-viewer docs: https://modelviewer.dev/docs/index.html
- Google Scene Viewer model requirements: https://developers.google.com/ar/develop/scene-viewer
- Blender USD export: https://docs.blender.org/manual/en/latest/files/import_export/usd.html
- KTX-Software releases: https://github.com/KhronosGroup/KTX-Software/releases

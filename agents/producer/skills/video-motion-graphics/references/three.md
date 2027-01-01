# three.js in a HyperFrames composition

Tested on 2026-12-27 with HyperFrames 0.10.1 and three.js 0.180.0: `lint` 0 errors, and the frames at 0, 0.5, 1.5 and 3 s showed the box at the angle its time asks for, on both machines below.

| Machine | 4 s, 1080x1920, 30 fps, draft quality |
|---|---|
| Laptop with a GPU | rendered in 4.2 s |
| Linux container, 2 CPU cores, no GPU | rendered in 10.2 s |

The scene was one box and two lights. Shadows, many lights, large textures and heavy models take longer without a GPU: measure a draft before you promise a time.

## Setup

Run in the project folder. It puts the library next to the composition, so the render does not fetch it.

```bash
mkdir -p assets
npm pack three@0.180.0 --silent
tar -xzf three-0.180.0.tgz -C assets --strip-components=2 package/build/three.module.js package/build/three.core.js
rm three-0.180.0.tgz
```

## Composition

```html
<!doctype html>
<html lang="en" data-resolution="portrait">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=1080, height=1920" />
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
  <script type="importmap">{ "imports": { "three": "./assets/three.module.js" } }</script>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    html, body { width: 1080px; height: 1920px; overflow: hidden; background: #0b1020; color: #fff; font-family: "Inter", sans-serif; font-weight: 900; }
    #scene { position: absolute; inset: 0; width: 1080px; height: 1920px; }
    #title { position: absolute; left: 120px; top: 320px; width: 768px; text-align: center; font-size: 84px; }
  </style>
</head>
<body>
  <div id="root" data-composition-id="main" data-start="0" data-duration="4" data-width="1080" data-height="1920">
    <canvas id="scene" class="clip" data-start="0" data-duration="4" data-track-index="0"></canvas>
    <div id="title" class="clip" data-start="0" data-duration="4" data-track-index="1">One queue</div>
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
    const clock = { t: 0 };
    let draw = () => {};
    tl.fromTo(clock, { t: 0 }, { t: 4, duration: 4, ease: "none", onUpdate: () => draw(clock.t) }, 0);
    window.__timelines = window.__timelines || {};
    window.__timelines["main"] = tl;
  </script>
  <script type="module">
    import * as THREE from "three";
    const canvas = document.getElementById("scene");
    const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
    renderer.setPixelRatio(1);
    renderer.setSize(1080, 1920, false);
    const scene = new THREE.Scene();
    scene.background = new THREE.Color("#0b1020");
    const camera = new THREE.PerspectiveCamera(40, 1080 / 1920, 0.1, 100);
    camera.position.set(0, 1, 9);
    camera.lookAt(0, 0, 0);
    scene.add(new THREE.HemisphereLight("#ffffff", "#334466", 2));
    const sun = new THREE.DirectionalLight("#ffffff", 3);
    sun.position.set(3, 5, 4);
    scene.add(sun);
    const box = new THREE.Mesh(new THREE.BoxGeometry(2, 2, 2), new THREE.MeshStandardMaterial({ color: "#ffd23f" }));
    scene.add(box);
    draw = (t) => {
      box.rotation.y = (t / 4) * Math.PI * 2;
      box.position.y = Math.abs(Math.sin(t * Math.PI)) * 1.2;
      renderer.render(scene, camera);
    };
    draw(clock.t);
  </script>
</body>
</html>
```

## Rules

- `draw(t)` is the only place that moves anything. Frame 90 has to look the same whether or not frame 89 was drawn, so never add to a value from the frame before.
- Call `draw(clock.t)` once at the end of the module: frame 0 is captured before the timeline moves.
- `preserveDrawingBuffer: true` keeps the picture in the canvas until the renderer captures it. `setPixelRatio(1)` keeps the canvas at the size of the video.
- A clip inside a model plays with `mixer.setTime(t)`, never `mixer.update(delta)`.
- Models and textures: use top-level `await` on the loader before the first `draw`, from files in `assets/`. This part was not in the test above, so check frame 0 in a snapshot.
- Particles and random placement: compute them once with a seeded generator, before the first `draw`.
- Keep HTML text clear of the object: a title over a bright face loses contrast.

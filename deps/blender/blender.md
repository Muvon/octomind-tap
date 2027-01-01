# blender/blender

Blender, the open-source 3D suite, run without a window: `blender --background --python script.py` opens no interface, runs the script with the `bpy` Python module, and exits. The agent drives it through the shell for modelling, modifiers, materials, renders and glTF, OBJ, STL or FBX export.

The script installs release 5.3.1 for the current user, with no root and no password: it downloads the official build from download.blender.org, checks its SHA-256, and writes a `blender` command into `~/.local/bin`. Platforms: macOS on Apple silicon (app in `~/Applications`, or an existing `/Applications/Blender.app` is reused), Linux x86_64 (unpacked under `~/.local/share/octomind/blender`), and Windows x64 or arm64. Release 5.3 has no Intel Mac build and no Linux arm64 build, so the script stops with a message there. The Linux build needs OpenGL, X11 and xkbcommon libraries even with `--background`. Where they are missing, root on Debian or Ubuntu gets them from apt; any other user gets them from conda-forge, in `~/.local/share/octomind/pkgs/blender-libs`, where only the `blender` command uses them.

## Key Commands

| Command | Description |
|---------|-------------|
| `blender --version` | Print the installed version |
| `blender --background --factory-startup --python-exit-code 1 --python build.py` | Run a script with no window, ignoring the user's startup file; exit 1 when the script raises |
| `blender --background scene.blend --python edit.py -- --size 40` | Open a file, run a script; arguments after `--` go to the script, not to Blender |
| `blender --background scene.blend --render-output //render_#### --render-format PNG --render-frame 1` | Render one frame next to the .blend file |
| `blender --background --python-expr "import bpy; print(bpy.app.version_string)"` | Run a one-line expression |

## Common Usage

```bash
# Build geometry from a script and export glTF, failing loudly on any Python error
blender --background --factory-startup --python-exit-code 1 --python build.py -- --out model-out/part

# Render a saved scene to a PNG the agent can open
blender --background model-out/part/part.blend --render-output //preview_#### --render-format PNG --render-frame 1
```

## Links

- [Homepage](https://www.blender.org)
- [Command-line arguments](https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html)
- [Python API](https://docs.blender.org/api/current/)
- [Releases and checksums](https://download.blender.org/release/Blender5.3/)

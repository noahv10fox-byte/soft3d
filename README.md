# soft3d

A software 3D rasterizer: vertex transform, z-buffer, diffuse lighting and
PNG output, with an OBJ loader and a demo scene.

## Quick start

```sh
python examples/gen_cube.py
soft3d render examples/cube.obj --out render.png
```

## Limits

- No textures, shadows or anti-aliasing.
- Simple perspective projection.
- CPU-bound, small resolutions.
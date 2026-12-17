import math
from .obj import Vec3, sub, cross, dot, normalize


def write_png(path, width, height, rgb):
    import struct, zlib
    def chunk(typ, data):
        return struct.pack(">I", len(data)) + typ + data + struct.pack(">I", zlib.crc32(typ + data) & 0xffffffff)
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        for x in range(width):
            i = y * width + x
            r, g, b = rgb[i]
            raw.extend((r, g, b))
    compressed = zlib.compress(bytes(raw))
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")
        f.write(chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)))
        f.write(chunk(b"IDAT", compressed))
        f.write(chunk(b"IEND", b""))


def render(mesh, out_path, width=320, height=240):
    zbuf = [[float("inf")] * width for _ in range(height)]
    img = [(0, 0, 0)] * (width * height)
    light = normalize(Vec3(1, 1, 1))
    base_color = (200, 120, 80)

    def project(v):
        z = v.z + 4.0
        if z <= 0.1:
            return None
        scale = width / 2.0
        sx = width / 2.0 + v.x * scale / z
        sy = height / 2.0 - v.y * scale / z
        return (sx, sy, z)

    for (a, b, c) in mesh.faces:
        va = mesh.verts[a]; vb = mesh.verts[b]; vc = mesh.verts[c]
        pa = project(va); pb = project(vb); pc = project(vc)
        if pa is None or pb is None or pc is None:
            continue
        n = normalize(cross(sub(vb, va), sub(vc, va)))
        diff = max(0.0, dot(n, light))
        shade = 0.2 + 0.8 * diff
        color = (int(base_color[0]*shade), int(base_color[1]*shade), int(base_color[2]*shade))

        xs = [pa[0], pb[0], pc[0]]
        ys = [pa[1], pb[1], pc[1]]
        xmin = max(0, int(min(xs)))
        xmax = min(width-1, int(max(xs)) + 1)
        ymin = max(0, int(min(ys)))
        ymax = min(height-1, int(max(ys)) + 1)

        def area(x1, y1, x2, y2, x3, y3):
            return (x2-x1)*(y3-y1) - (x3-x1)*(y2-y1)

        A = area(pa[0], pa[1], pb[0], pb[1], pc[0], pc[1])
        if A == 0:
            continue
        for y in range(ymin, ymax+1):
            for x in range(xmin, xmax+1):
                w0 = area(x, y, pb[0], pb[1], pc[0], pc[1])
                w1 = area(pa[0], pa[1], x, y, pc[0], pc[1])
                w2 = area(pa[0], pa[1], pb[0], pb[1], x, y)
                if (w0 >= 0 and w1 >= 0 and w2 >= 0) or (w0 <= 0 and w1 <= 0 and w2 <= 0):
                    w0 /= A; w1 /= A; w2 /= A
                    depth = w0*pa[2] + w1*pb[2] + w2*pc[2]
                    if depth < zbuf[y][x]:
                        zbuf[y][x] = depth
                        img[y*width + x] = color
    write_png(out_path, width, height, img)
    return out_path
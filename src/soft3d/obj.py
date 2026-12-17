import math


class Vec3:
    def __init__(self, x, y, z):
        self.x = x; self.y = y; self.z = z

    def __add__(self, o): return Vec3(self.x+o.x, self.y+o.y, self.z+o.z)
    def __sub__(self, o): return Vec3(self.x-o.x, self.y-o.y, self.z-o.z)
    def __mul__(self, s): return Vec3(self.x*s, self.y*s, self.z*s)


def sub(a, b): return Vec3(a.x-b.x, a.y-b.y, a.z-b.z)
def cross(a, b): return Vec3(a.y*b.z - a.z*b.y, a.z*b.x - a.x*b.z, a.x*b.y - a.y*b.x)
def dot(a, b): return a.x*b.x + a.y*b.y + a.z*b.z
def normalize(v):
    l = math.sqrt(v.x*v.x + v.y*v.y + v.z*v.z)
    if l == 0: return v
    return Vec3(v.x/l, v.y/l, v.z/l)


class Mesh:
    def __init__(self):
        self.verts = []
        self.faces = []

    def add_face(self, idxs):
        self.faces.append(idxs)


def load_obj(path):
    mesh = Mesh()
    verts = []
    faces = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if parts[0] == "v":
                verts.append(Vec3(float(parts[1]), float(parts[2]), float(parts[3])))
            elif parts[0] == "f":
                idxs = []
                for p in parts[1:]:
                    vi = p.split("/")[0]
                    idxs.append(int(vi) - 1)
                for i in range(1, len(idxs)-1):
                    faces.append((idxs[0], idxs[i], idxs[i+1]))
    mesh.verts = verts
    mesh.faces = faces
    return mesh
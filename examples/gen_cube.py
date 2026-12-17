import os
out = os.path.join(os.path.dirname(__file__), "cube.obj")
verts = [
 (1,1,1), (1,1,-1), (1,-1,1), (1,-1,-1),
 (-1,1,1), (-1,1,-1), (-1,-1,1), (-1,-1,-1),
]
faces = [
 (0,2,3), (0,3,1),
 (4,5,7), (4,7,6),
 (0,1,5), (0,5,4),
 (2,6,7), (2,7,3),
 (0,4,6), (0,6,2),
 (1,3,7), (1,7,5),
]
with open(out, "w") as f:
    for v in verts:
        f.write(f"v {v[0]} {v[1]} {v[2]}\n")
    for a,b,c in faces:
        f.write(f"f {a+1} {b+1} {c+1}\n")
print("wrote", out)
import os, subprocess, sys
from soft3d.obj import load_obj


def test_obj():
    cube = os.path.join(os.path.dirname(__file__), "..", "examples", "cube.obj")
    if not os.path.exists(cube):
        subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "examples", "gen_cube.py")], check=True)
    mesh = load_obj(cube)
    assert len(mesh.verts) == 8
    assert len(mesh.faces) == 12
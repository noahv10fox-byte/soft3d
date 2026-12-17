import os, subprocess, sys
from soft3d.obj import load_obj
from soft3d.render import render


def test_render(tmp_path):
    cube = os.path.join(os.path.dirname(__file__), "..", "examples", "cube.obj")
    if not os.path.exists(cube):
        subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "examples", "gen_cube.py")], check=True)
    mesh = load_obj(cube)
    out = tmp_path / "r.png"
    render(mesh, str(out))
    assert out.exists() and out.stat().st_size > 0
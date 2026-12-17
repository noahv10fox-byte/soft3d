import argparse
from .obj import load_obj
from .render import render


def main():
    parser = argparse.ArgumentParser(prog="soft3d")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("render")
    p.add_argument("obj")
    p.add_argument("--out", default="render.png")
    p.add_argument("--width", type=int, default=320)
    p.add_argument("--height", type=int, default=240)
    args = parser.parse_args()
    mesh = load_obj(args.obj)
    render(mesh, args.out, args.width, args.height)
    print("Wrote", args.out)


if __name__ == "__main__":
    main()
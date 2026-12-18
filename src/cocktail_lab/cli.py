"""CLI: demo | balance <file.json> | grafico [out] | serve [port] | --version"""
import json
import sys

from .core import analyze, demo_result
from .grafico import grafico_svg
from .server import PORT, serve


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    if cmd in ("--version", "version"):
        print("ara1926 1.0.0")
    elif cmd == "demo":
        print(json.dumps(demo_result(), indent=2, ensure_ascii=False))
    elif cmd == "balance":
        if len(args) < 2:
            print("usage: ara1926 balance <file.json>", file=sys.stderr)
            return 2
        with open(args[1], encoding="utf-8") as fh:
            print(json.dumps(analyze(json.load(fh)), indent=2, ensure_ascii=False))
    elif cmd == "grafico":
        out = args[1] if len(args) > 1 else "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(grafico_svg())
        print("grafico -> " + out)
    elif cmd == "serve":
        serve(int(args[1]) if len(args) > 1 else PORT)
    else:
        print("commands: demo | balance <file.json> | grafico [out] | serve [port] | --version", file=sys.stderr)
        return 2
    return 0

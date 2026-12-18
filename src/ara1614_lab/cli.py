import json, sys
from .core import DEFAULTS, OUTPUT_KEYS, OUTPUT_UNITS, calculate, grafico_svg, values_from_object
from .server import serve
def print_vals(v):
    for k,x,u in zip(OUTPUT_KEYS,calculate(v),OUTPUT_UNITS): print(f"  {k} = {x:.4f} {u}")
def main(argv=None):
    raw=list(sys.argv[1:] if argv is None else argv); args=[]; i=0
    while i<len(raw):
        if raw[i]=="--lang": i+=2
        else: args.append(raw[i]); i+=1
    cmd=args[0] if args else "demo"
    if cmd in ("--version","version"): print("ara1614 1.0.0")
    elif cmd=="demo": print("ARA 1614 Projectile Motion Lab — demo (2026-12-18)"); print_vals(DEFAULTS)
    elif cmd in ("calculate","analyze"):
        if len(args)<2: print("usage: calculate exemplo/input.json",file=sys.stderr); return 2
        with open(args[1],encoding="utf-8") as f: print_vals(values_from_object(json.load(f)))
    elif cmd=="grafico":
        with open(args[1] if len(args)>1 else "assets/grafico.svg","w",encoding="utf-8") as f: f.write(grafico_svg())
    elif cmd=="serve": serve()
    else: print("commands: demo|calculate|grafico|serve|--version",file=sys.stderr); return 2
    return 0

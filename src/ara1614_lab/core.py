import math
FIELD_KEYS=['speedMps', 'angleDeg', 'heightM', 'gravity']
OUTPUT_KEYS=['range', 'maxHeight', 'flightTime', 'vx', 'vy']
OUTPUT_UNITS=['m', 'm', 's', 'm/s', 'm/s']
DEFAULTS=[20, 45, 2, 9.81]
MINS=[0.1, 0, 0, 0.1]
MAXS=[1000, 90, 10000, 100]
def validate(v):
    if len(v)!=4: raise ValueError("need 4 inputs")
    for i,x in enumerate(v):
        if not math.isfinite(x) or x<MINS[i] or x>MAXS[i]: raise ValueError("input out of range: "+FIELD_KEYS[i])
def calculate(v):
    validate(v)
    th=math.radians(v[1]); vx=v[0]*math.cos(th); vy=v[0]*math.sin(th)
    t=(vy+math.sqrt(vy*vy+2*v[3]*v[2]))/v[3]
    return [vx*t, v[2]+vy*vy/(2*v[3]), t, vx, vy]
def demo_values(): return calculate(DEFAULTS)
def input_map(v): return dict(zip(FIELD_KEYS,v))
def values_from_object(m):
    v=[float(m[k]) for k in FIELD_KEYS]; validate(v); return v
def grafico_svg():
    vals=demo_values(); parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 420"><rect width="760" height="420" fill="#070b14"/>',
      '<text x="36" y="48" font-family="sans-serif" font-size="26" font-weight="bold" fill="#eef2ff">ARA 1614 Projectile Motion Lab</text>']
    for i,v in enumerate(vals):
        w=min(640,40+560*math.log10(1+abs(v))/3); y=84+i*62
        parts.append(f'<text x="36" y="{y}" font-family="sans-serif" font-size="15" fill="#aeb9d4">{OUTPUT_KEYS[i]}</text><rect x="36" y="{y+8}" width="{w:.2f}" height="24" rx="8" fill="#fbbf24"/><text x="{48+w:.2f}" y="{y+26}" font-family="sans-serif" font-size="15" fill="#eef2ff">{v:.4f} {OUTPUT_UNITS[i]}</text>')
    parts.append("</svg>\n"); return "".join(parts)

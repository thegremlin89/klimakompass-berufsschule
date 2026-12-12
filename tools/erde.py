# Erzeugt assets/img/erde.svg: Erdkugel mit Europa in der Mitte (orthografische Projektion, 10° O, 46° N),
# Küstenlinien aus Natural Earth 1:110 Mio. (gemeinfrei), stark vereinfacht und weich gezeichnet.
# Aufruf: python3 tools/erde.py ne_110m_land.geojson assets/img/erde.svg
# Daten: https://github.com/nvkelso/natural-earth-vector (geojson/ne_110m_land.geojson)
import json, math, random, sys
random.seed(7)
LON0, LAT0 = math.radians(10), math.radians(46)
R, C = 28.0, 32.0
def proj(lon, lat):
    lon, lat = math.radians(lon), math.radians(lat)
    cosc = math.sin(LAT0)*math.sin(lat) + math.cos(LAT0)*math.cos(lat)*math.cos(lon-LON0)
    x = math.cos(lat)*math.sin(lon-LON0)
    y = math.cos(LAT0)*math.sin(lat) - math.sin(LAT0)*math.cos(lat)*math.cos(lon-LON0)
    if cosc < 0:
        n = math.hypot(x, y) or 1; x, y = x/n, y/n
    return C + R*x, C - R*y, cosc >= 0
def rdp(pts, eps):
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]
    dmax, idx = 0, 0
    for i in range(1, len(pts)-1):
        p = pts[i]
        dx, dy = b[0]-a[0], b[1]-a[1]
        L = math.hypot(dx, dy) or 1e-9
        d = abs(dy*p[0]-dx*p[1]+b[0]*a[1]-b[1]*a[0])/L
        if d > dmax: dmax, idx = d, i
    if dmax > eps: return rdp(pts[:idx+1], eps)[:-1] + rdp(pts[idx:], eps)
    return [a, b]
def flaeche(p):
    return abs(sum(p[i][0]*p[i-1][1]-p[i-1][0]*p[i][1] for i in range(len(p))))/2
def glatt(p):
    # geschlossene Kurve durch Mittelpunkte (quadratische Bezier), leichte Unregelmäßigkeit
    p = [(x+random.uniform(-.25,.25), y+random.uniform(-.25,.25)) for x,y in p]
    m = [((p[i][0]+p[(i+1)%len(p)][0])/2, (p[i][1]+p[(i+1)%len(p)][1])/2) for i in range(len(p))]
    s = f'M{m[-1][0]:.1f} {m[-1][1]:.1f}'
    for i in range(len(p)):
        s += f'Q{p[i][0]:.1f} {p[i][1]:.1f} {m[i][0]:.1f} {m[i][1]:.1f}'
    return s+'Z'
land = json.load(open(sys.argv[1]))
pfade = []
for f in land['features']:
    g = f['geometry']
    polys = g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for poly in polys:
        ring = poly[0]
        pr = [proj(lo, la) for lo, la in ring]
        if not any(v for _,_,v in pr): continue
        pts = [(x, y) for x, y, _ in pr]
        h = len(pts)//2
        pts = rdp(pts[:h+1], 0.7)[:-1] + rdp(pts[h:], 0.7)[:-1]
        if len(pts) < 3 or flaeche(pts) < 1.2: continue
        pfade.append(glatt(pts))
# leicht unregelmäßiger Umriss
def kreis(r, n=14, w=.35):
    pts=[(C+(r+random.uniform(-w,w))*math.cos(2*math.pi*i/n), C+(r+random.uniform(-w,w))*math.sin(2*math.pi*i/n)) for i in range(n)]
    return glatt(pts)
umriss = kreis(R)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Erdkugel mit Europa und Afrika">
<defs><clipPath id="k"><path d="{umriss}"/></clipPath></defs>
<path d="{umriss}" fill="#8fd19e"/>
<g clip-path="url(#k)" fill="#1f7a45" stroke="#14663a" stroke-width=".8" stroke-linejoin="round">
{chr(10).join(f'<path d="{p}"/>' for p in pfade)}
</g>
<path d="M10.5 38Q12 46 18 51.5" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="2" stroke-linecap="round"/>
<path d="{umriss}" fill="none" stroke="#14663a" stroke-width="2.4" stroke-linejoin="round"/>
</svg>
'''
open(sys.argv[2],'w').write(svg)
print(len(pfade), len(svg))

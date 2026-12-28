"""Cálculos de la fase 1 (cifras C1-C10 de FASE1_INVESTIGACION.md). Datos abiertos; cualquiera puede repetirlo.
Requiere: pip install pyproj shapely. Descarga (dominio público):
  airports.csv  ← https://raw.githubusercontent.com/davidmegginson/ourairports-data/main/airports.csv
  ne50.geojson  ← https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson
Uso: python3 calculos.py DIR_DATOS"""
import sys, os, csv, json, math
from pyproj import Geod
from shapely.geometry import shape, Point

D = sys.argv[1] if len(sys.argv) > 1 else '.'
g = Geod(ellps='WGS84')
AP = {r['iata_code']: (float(r['latitude_deg']), float(r['longitude_deg'])) for r in csv.DictReader(open(os.path.join(D, 'airports.csv'))) if r['iata_code'] in ('MAD', 'BCN', 'NRT', 'JFK', 'LAX', 'EZE')}
NE = json.load(open(os.path.join(D, 'ne50.geojson')))['features']


def loxodromica(la1, lo1, la2, lo2, R=6371.0088):
    """Línea de rumbo constante (recta en Mercator), en km, sobre una esfera de radio medio."""
    p1, p2 = math.radians(la1), math.radians(la2); dphi = p2 - p1
    dpsi = math.log(math.tan(math.pi / 4 + p2 / 2) / math.tan(math.pi / 4 + p1 / 2)); q = dphi / dpsi if abs(dpsi) > 1e-12 else math.cos(p1)
    dl = math.radians(lo2 - lo1)
    if abs(dl) > math.pi: dl = -(2 * math.pi - dl) if dl > 0 else 2 * math.pi + dl
    return math.hypot(dphi, q * dl) * R


def area_geo(geom):
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]; a = 0
    for p in polys:
        for k, ring in enumerate(p):
            lon, lat = zip(*ring); ar, _ = g.polygon_area_perimeter(lon, lat); a += abs(ar) * (1 if k == 0 else -1)
    return a / 1e6


def area_mercator(geom, R=6371.0):
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]; tot = 0
    for p in polys:
        xs = [math.radians(x) * R for x, y in p[0]]; ys = [R * math.log(math.tan(math.pi / 4 + math.radians(max(min(y, 85), -85)) / 2)) for x, y in p[0]]
        tot += abs(sum(xs[i] * ys[i + 1] - xs[i + 1] * ys[i] for i in range(len(xs) - 1))) / 2
    return tot


paises = [(f['properties']['ADMIN'], shape(f['geometry'])) for f in NE]
for a, b in [('MAD', 'NRT'), ('MAD', 'LAX'), ('MAD', 'JFK'), ('MAD', 'EZE'), ('BCN', 'LAX')]:
    (la1, lo1), (la2, lo2) = AP[a], AP[b]
    az, _, dist = g.inv(lo1, la1, lo2, la2); pts = g.npts(lo1, la1, lo2, la2, 600); rh = loxodromica(la1, lo1, la2, lo2); km = dist / 1000
    seq = []
    for lo, la in pts:
        n = next((c for c, s in paises if s.contains(Point(lo, la))), None)
        if n and (not seq or seq[-1] != n): seq.append(n)
    print(f'{a}-{b}: geodésica {km:.0f} km · rumbo inicial {az:.0f}° · lat. máx. {max(p[1] for p in pts):.1f}° · loxodrómica {rh:.0f} km · +{rh - km:.0f} km ({100 * (rh - km) / km:.1f} %)')
    print('   países:', ' → '.join(dict.fromkeys(seq)))
A = {f['properties']['ADMIN']: (area_geo(f['geometry']), area_mercator(f['geometry']), f['properties'].get('CONTINENT')) for f in NE}
afr = [v for v in A.values() if v[2] == 'Africa']
print(f"Groenlandia real {A['Greenland'][0]:,.0f} km² · Mercator {A['Greenland'][1]:,.0f}")
print(f"África real {sum(v[0] for v in afr):,.0f} km² · Mercator {sum(v[1] for v in afr):,.0f} · ratio real {sum(v[0] for v in afr) / A['Greenland'][0]:.1f}")
print(f"España real {A['Spain'][0]:,.0f} km² · Mercator ×{A['Spain'][1] / A['Spain'][0]:.2f}")
for lat in (40, 72): print(f'factor de área Mercator a {lat}°: {1 / math.cos(math.radians(lat)) ** 2:.2f}')

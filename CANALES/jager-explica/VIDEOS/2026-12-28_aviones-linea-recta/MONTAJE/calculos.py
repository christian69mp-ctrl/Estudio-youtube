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


def loxodromica(la1, lo1, la2, lo2, R=None):
    """Línea de rumbo constante (recta en Mercator), en km, SOBRE EL ELIPSOIDE WGS 84, el mismo modelo que la geodésica.
    Corrección del 28/12 (verificación de hechos de Operaciones): antes se medía sobre una esfera y se restaba a una geodésica
    WGS 84, mezclando dos modelos. Método: rumbo α con la latitud isométrica elipsoidal ψ; distancia = Δ(arco de meridiano)/cos α;
    por un paralelo, N·cos φ·Δλ."""
    a = 6378137.0; f = 1 / 298.257223563; e2 = f * (2 - f); e = math.sqrt(e2)
    psi = lambda p: math.atanh(math.sin(p)) - e * math.atanh(e * math.sin(p))
    def arco(p, n=4000):
        h = p / n; g = lambda x: a * (1 - e2) / (1 - e2 * math.sin(x) ** 2) ** 1.5
        return h / 3 * (g(0) + g(p) + sum((4 if k % 2 else 2) * g(k * h) for k in range(1, n)))
    p1, p2 = math.radians(la1), math.radians(la2); dl = math.radians(lo2 - lo1)
    if abs(dl) > math.pi: dl = -(2 * math.pi - dl) if dl > 0 else 2 * math.pi + dl
    if abs(p2 - p1) < 1e-12: return a / math.sqrt(1 - e2 * math.sin(p1) ** 2) * math.cos(p1) * abs(dl) / 1000
    al = math.atan2(dl, psi(p2) - psi(p1)); return abs((arco(p2) - arco(p1)) / math.cos(al)) / 1000


def area_geo(geom):
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]; a = 0
    for p in polys:
        for k, ring in enumerate(p):
            lon, lat = zip(*ring); ar, _ = g.polygon_area_perimeter(lon, lat); a += abs(ar) * (1 if k == 0 else -1)
    return a / 1e6


def area_mercator(geom, R=6371.0):
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]; tot = 0
    for p in polys:
        xs = [math.radians(x) * R for x, y in p[0]]; ys = [R * math.log(math.tan(math.pi / 4 + math.radians(max(min(y, 85.06), -85.06)) / 2)) for x, y in p[0]]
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

# ---- cifras añadidas en la fase 2 (C11-C17)
psi = lambda la: math.log(math.tan(math.pi / 4 + math.radians(la) / 2))
la, lo = 40.4168, -3.7038
ant = Point(lo + 180, -la); print('C11 antípoda de Madrid:', -la, lo + 180, '→', min((s.distance(ant), c) for c, s in paises)[1])
for lat in (0, 40.4, 72, 80): print(f'C12 círculo de Tissot a {lat}°: {1 / math.cos(math.radians(lat)):.2f} veces más ancho en Mercator')
AR = {f['properties']['ADMIN']: area_geo(f['geometry']) for f in NE}; afr_r = sum(v[0] for v in afr)
print(f"C13 EE. UU. + China + India = {AR['United States of America'] + AR['China'] + AR['India']:,.0f} km²; resto de África = {afr_r - AR['United States of America'] - AR['China'] - AR['India']:,.0f} km² ≈ {(afr_r - AR['United States of America'] - AR['China'] - AR['India']) / AR['Spain']:.1f} Españas")
AP2 = {r['iata_code']: (float(r['latitude_deg']), float(r['longitude_deg'])) for r in csv.DictReader(open(os.path.join(D, 'airports.csv'))) if r['iata_code'] in ('MAD', 'SYD', 'TFN', 'NRT')}
for b in ('SYD', 'TFN'):
    (a1, o1), (a2, o2) = AP2['MAD'], AP2[b]; _, _, dd = g.inv(o1, a1, o2, a2); print(f'C14 MAD-{b}: {dd / 1000:.0f} km · loxodrómica +{loxodromica(a1, o1, a2, o2) - dd / 1000:.0f} km')
print(f"C15 Rusia/África real {AR['Russia'] / afr_r:.2f} · en Mercator {A['Russia'][1] / sum(v[1] for v in afr):.2f}")
(a1, o1), (a2, o2) = AP2['MAD'], AP2['NRT']; pts = g.npts(o1, a1, o2, a2, 3000); prev = None
for lo_, la_ in pts:
    if prev and ((prev < 66.5634 <= la_) or (prev >= 66.5634 > la_)): print(f'C16 cruza el círculo polar en {lo_:.1f}° E a {g.inv(o1, a1, lo_, la_)[2] / 1000:.0f} km de Madrid')
    prev = la_
m = max(pts, key=lambda p: p[1]); print(f'C16 punto más al norte {m[1]:.2f}° a {g.inv(o1, a1, m[0], m[1])[2] / 1000:.0f} km de Madrid')
for n, (cla, clo) in {'París': (48.86, 2.35), 'Copenhague': (55.68, 12.57), 'Estocolmo': (59.33, 18.07)}.items():
    print(f'C16 {n} a {min(g.inv(clo, cla, p[0], p[1])[2] for p in pts) / 1000:.0f} km de la línea')
az = math.degrees(math.atan2(math.radians(o2 - o1), psi(a2) - psi(a1))); seq = []
for i in range(601):
    t = i / 600; lo_ = o1 + (o2 - o1) * t; la_ = math.degrees(2 * math.atan(math.exp(psi(a1) + (psi(a2) - psi(a1)) * t)) - math.pi / 2)
    n = next((c for c, s in paises if s.contains(Point(lo_, la_))), None)
    if n and (not seq or seq[-1] != n): seq.append(n)
print(f'C17 loxodrómica MAD-NRT: rumbo {az:.1f}° · ' + ' → '.join(dict.fromkeys(seq)))

# C18 (28/12, script doctor E1): perímetro de un paralelo sobre WGS 84 = 2π·N(φ)·cos φ, con N el radio de curvatura del primer vertical
def paralelo_km(lat):
    a = 6378137.0; f = 1 / 298.257223563; e2 = f * (2 - f); p = math.radians(lat)
    return 2 * math.pi * a / math.sqrt(1 - e2 * math.sin(p) ** 2) * math.cos(p) / 1000
print(f"C18 vuelta al mundo: ecuador {paralelo_km(0):,.0f} km · paralelo 60° N {paralelo_km(60):,.0f} km · Helsinki (60,17° N) {paralelo_km(60.17):,.0f} km · Madrid (40,42° N) {paralelo_km(40.42):,.0f} km")

# C16b (28/12, v6, revisión de Operaciones): ¿a cuánto pasa la línea de Estocolmo? Depende de los extremos que se tomen.
#   Con los AEROPUERTOS (MAD-NRT, como todas las cifras del vídeo) la geodésica pasa a ~5 km del centro de Estocolmo;
#   con los CENTROS de Madrid y Tokio, a ~21-25 km según qué punto se tome por «centro». Todas son correctas para sus extremos → el guion dice «pasa rozando Estocolmo».
def dist_min(p1, p2, c, n=20000):
    return min(g.inv(c[1], c[0], lo_, la_)[2] for lo_, la_ in g.npts(p1[1], p1[0], p2[1], p2[0], n)) / 1000
EST = (59.33, 18.07)
print(f"C16b Estocolmo: {dist_min(AP2['MAD'], AP2['NRT'], EST):.1f} km de la geodésica MAD-NRT (aeropuertos) · "
      f"{dist_min((40.4168, -3.7038), (35.6812, 139.7671), EST):.1f} km de la geodésica Madrid-Tokio (centros) → «pasa rozando Estocolmo»")

"""Mosaicos de OpenStreetMap (© OpenStreetMap contributors, ODbL) para Jubany. Política de teselas: UA identificable, ≤1 petición/s, caché.
Solo centros de ciudad (sin marcar edificios concretos: no hay geocodificador accesible y no se señala ninguna vivienda)."""
import os, math, time, json, urllib.request
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'MATERIAL', 'osm'); os.makedirs(D, exist_ok=True)
UA = 'EstudioDocBot/1.0 (https://www.youtube.com/@historiasprohibidas-s5h)'
def tile_xy(lat, lon, z):
    n = 2 ** z; return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
def tesela(z, x, y):
    f = os.path.join(D, 'tiles', f'{z}_{x}_{y}.png'); os.makedirs(os.path.dirname(f), exist_ok=True)
    if not os.path.exists(f):
        req = urllib.request.Request(f'https://tile.openstreetmap.org/{z}/{x}/{y}.png', headers={'User-Agent': UA})
        open(f, 'wb').write(urllib.request.urlopen(req, timeout=30).read()); time.sleep(1.05)
    return Image.open(f).convert('RGB')
def mosaico(nombre, lat, lon, z, nx=8, ny=5):
    cx, cy = tile_xy(lat, lon, z); x0 = int(cx) - nx // 2; y0 = int(cy) - ny // 2
    im = Image.new('RGB', (nx * 256, ny * 256))
    for i in range(nx):
        for j in range(ny): im.paste(tesela(z, x0 + i, y0 + j), (i * 256, j * 256))
    im.save(os.path.join(D, nombre + '.png'))
    meta = dict(z=z, x0=x0, y0=y0, lat=lat, lon=lon, px=((cx - x0) * 256, (cy - y0) * 256)); json.dump(meta, open(os.path.join(D, nombre + '.json'), 'w')); return meta
SABADELL = (41.5463, 2.1086); BARCELONA = (41.3874, 2.1686); MADRID = (40.4168, -3.7038)   # centros de ciudad (coordenadas de referencia públicas)
if __name__ == '__main__':
    for z in (6, 8, 10, 12, 14): print(mosaico(f'sabadell_z{z}', *SABADELL, z))
    for z in (10, 12, 14): print(mosaico(f'barcelona_z{z}', *BARCELONA, z))
    print(mosaico('ruta_z6', (SABADELL[0] + MADRID[0]) / 2, (SABADELL[1] + MADRID[1]) / 2, 6, 8, 5))

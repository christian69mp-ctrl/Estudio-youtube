"""Mosaicos de OpenStreetMap (© OpenStreetMap contributors, ODbL) para los mapas de calle del piloto.
Política de teselas: User-Agent identificable, ≤1 petición/s, caché local. Uso: python3 osm_mosaico.py"""
import os, math, time, json, urllib.request
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'MATERIAL', 'osm'); os.makedirs(D, exist_ok=True)
UA = 'EstudioDocBot/1.0 (https://www.youtube.com/@historiasprohibidas-s5h)'
def tile_xy(lat, lon, z):
    n = 2 ** z; x = (lon + 180) / 360 * n; y = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n; return x, y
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
        for j in range(ny):
            im.paste(tesela(z, x0 + i, y0 + j), (i * 256, j * 256))
    im.save(os.path.join(D, nombre + '.png'))
    meta = dict(z=z, x0=x0, y0=y0, lat=lat, lon=lon, px=((cx - x0) * 256, (cy - y0) * 256))
    json.dump(meta, open(os.path.join(D, nombre + '.json'), 'w')); return meta
if __name__ == '__main__':
    CRUCE = (39.4652037, -0.3665163)     # nodo común de Carrer de Joaquín Costa y Carrer de Borriana (API de OSM, 26/12/2026)
    for z, nx, ny in ((12, 8, 5), (14, 8, 5), (16, 8, 5), (17, 8, 5)):
        print(mosaico(f'valencia_z{z}', *CRUCE, z, nx, ny))
    for z in (11, 13):
        print(mosaico(f'majadahonda_z{z}', 40.473, -3.872, z, 8, 5))

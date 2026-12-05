"""Genera imágenes con la API de Gemini y las registra en MATERIAL/catalogo.json (tipo 'ia').

Uso: python3 gemini.py VIDEO_DIR ID temas "prompt"   (requiere GEMINI_API_KEY o secreto de red en generativelanguage.googleapis.com)
Siempre 16:9, sin texto. Las imágenes generadas se marcan como recreación en el montaje.
"""
import os, sys, json, base64, urllib.request

KEY = os.environ.get('GEMINI_API_KEY')
MODELO = os.environ.get('GEMINI_IMG_MODEL', 'gemini-2.5-flash-image')
BASE = 'https://generativelanguage.googleapis.com/v1beta/models/'


def _post(url, body):
    h = {'Content-Type': 'application/json'}
    if KEY:
        url += ('&' if '?' in url else '?') + 'key=' + KEY   # el formulario seguro no admite su cabecera
    return json.load(urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode(), h), timeout=180))


def generar(vid, iid, temas, prompt):
    p = prompt + ' Formato horizontal 16:9. Fotografía realista, cinematográfica, sin texto, sin letras, sin logotipos, sin caras reconocibles.'
    r = _post(BASE + MODELO + ':generateContent', {'contents': [{'parts': [{'text': p}]}],
                                                   'generationConfig': {'responseModalities': ['IMAGE'], 'imageConfig': {'aspectRatio': '16:9'}}})
    parts = r['candidates'][0]['content']['parts']
    data = next(x['inlineData']['data'] for x in parts if 'inlineData' in x)
    dest = os.path.join(vid, 'MATERIAL', 'fotos'); os.makedirs(dest, exist_ok=True)
    ruta = os.path.join(dest, iid + '.jpg')
    from PIL import Image; import io
    Image.open(io.BytesIO(base64.b64decode(data))).convert('RGB').save(ruta, quality=92)
    c = os.path.join(vid, 'MATERIAL', 'catalogo.json'); cat = json.load(open(c)) if os.path.exists(c) else []
    cat = [x for x in cat if x['id'] != iid] + [dict(id=iid, tipo='ia', temas=temas, prompt=prompt, fuente='Gemini ' + MODELO)]
    json.dump(cat, open(c, 'w'), ensure_ascii=False, indent=1)
    print('ia', iid, ruta)


if __name__ == '__main__':
    vid, iid, temas, prompt = sys.argv[1:5]
    generar(vid, iid, temas.split(','), prompt)

"""PLACAS Y CARRUSELES DE IG @zittano — LÍNEA AZUL (la única aprobada para el grid).
Belu, 14/12 y 18/12/2026: todo carrusel o placa del feed sale con esta estética, igual a
"Tu apellido te delata" y "Tu título, válido en España". NUNCA fondo crema/blanco en el grid.
1080x1440. Fondo azul noche #1A1F3A, etiqueta bordó #8B1A1A, título Playfair blanca en mayúsculas,
palabra final en Playfair Bold inclinada dorada #C9A84C, bajada Rubik, logo blanco, "Deslizá →" dorado,
última placa con botón verde de WhatsApp #0a8f4a y "Si es ciudadanía italiana, es Zittano.".
Sin signo de apertura "¿".

Uso:  python3 fabrica/scripts/placa_azul.py fabrica/carruseles/<nombre>.json placas/
JSON: [{"tag": "...", "lineas": ["LINEA 1", "LINEA 2"], "dorada": "PALABRA", "bajada": "...", "cta": false}, ...]
Sale placas/<nombre>-1.png ... -N.png → https://www.zittano.com.ar/placas/<nombre>-N.png
"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np, sys, os, json

A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
FT = os.path.join(A, 'fonts')
LOGO = os.path.join(A, 'logo_dark.png')

W, H = 1080, 1440
NOCHE = (26, 31, 58)      # #1A1F3A  fondo azul noche (grid)
VINO = (139, 26, 26)      # #8B1A1A  etiqueta bordó
BRONCE = (201, 168, 76)   # #C9A84C  dorado itálica / Deslizá
BLANCO = (255, 255, 255)
BAJADA = (226, 229, 238)
VERDE = (10, 143, 74)     # #0a8f4a  botón WhatsApp

TITLE_TTF = os.path.join(FT, 'PlayfairDisplay-Regular.ttf')
# la itálica del grid es Playfair Bold inclinada (no la cursiva con T de fantasía)
ITAL_TTF = os.path.join(FT, 'PlayfairDisplay-Bold.ttf')
SKEW = 0.25
NOLIG = ['-liga', '-clig', '-dlig', '-hlig', '-calt']
f_arrow = ImageFont.truetype(os.path.join(FT, 'Inter-Regular.otf'), 32)
f_tag = ImageFont.truetype(os.path.join(FT, 'Rubik-Regular.ttf'), 38)
f_body = ImageFont.truetype(os.path.join(FT, 'Rubik-Regular.ttf'), 40)
f_btn = ImageFont.truetype(os.path.join(FT, 'Rubik-Regular.ttf'), 42)
f_small = ImageFont.truetype(os.path.join(FT, 'Rubik-Regular.ttf'), 26)
f_desl = ImageFont.truetype(os.path.join(FT, 'Rubik-Regular.ttf'), 32)
f_gest = ImageFont.truetype(os.path.join(FT, 'Rubik-Medium.ttf'), 22)

X = 74

# --- logo: icono y "ZITTANO" recortados del logo blanco oficial
logo = Image.open(LOGO).convert('RGBA')
a = np.array(logo)[:, :, 3]
rows = np.where(a.max(1) > 40)[0]
# bandas: icono / wordmark / gestoría
bands, st, pv = [], rows[0], rows[0]
for r in rows[1:]:
    if r - pv > 6:
        bands.append((st, pv)); st = r
    pv = r
bands.append((st, pv))
def crop_band(y0, y1):
    sub = logo.crop((0, y0, logo.width, y1 + 1))
    return sub.crop(sub.getbbox())
icon = crop_band(*bands[0])
word = crop_band(*bands[1])
icon = icon.resize((126, round(icon.height * 126 / icon.width)), Image.LANCZOS)
word = word.resize((250, round(word.height * 250 / word.width)), Image.LANCZOS)


def spaced(draw, xy, text, font, fill, tracking):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += font.getlength(ch) + tracking
    return x


def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if font.getlength(t) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


def slide(tag, lines, ital, body, cta=False):
    im = Image.new('RGB', (W, H), NOCHE)
    d = ImageDraw.Draw(im)
    # etiqueta
    tw = f_tag.getlength(tag)
    d.rectangle((72, 149, 72 + 66 + tw + 62, 229), fill=VINO)
    d.text((72 + 66, 189), tag, font=f_tag, fill=BLANCO, anchor='lm')
    # título (tamaño parejo en todo el carrusel; la itálica se achica solo si no entra)
    f_title = ImageFont.truetype(TITLE_TTF, TITLE_SIZE)
    base = 369
    for i, ln in enumerate(lines):
        d.text((X, base), ln, font=f_title, fill=BLANCO, anchor='ls', features=NOLIG)
        base += round(TITLE_SIZE * 1.075)
    isz = ITAL_SIZE
    while ImageFont.truetype(ITAL_TTF, isz).getlength(ital, features=NOLIG) + SKEW * isz * 0.71 > 930:
        isz -= 2
    f_ital = ImageFont.truetype(ITAL_TTF, isz)
    base += round(isz * 1.2) - round(TITLE_SIZE * 1.075)
    layer = Image.new('L', (W, H), 0)
    ImageDraw.Draw(layer).text((X, base), ital, font=f_ital, fill=255, anchor='ls', features=NOLIG)
    layer = layer.transform((W, H), Image.AFFINE, (1, SKEW, -SKEW * base, 0, 1, 0), resample=Image.BICUBIC)
    im.paste(Image.new('RGB', (W, H), BRONCE), (0, 0), layer)
    # bajada
    y = base + 204
    for ln in wrap(body, f_body, 890):
        d.text((X, y), ln, font=f_body, fill=BAJADA, anchor='ls')
        y += 50
    if cta:
        by = y + 30
        bw = 72 + 639
        d.rounded_rectangle((72, by, bw, by + 108), radius=54, fill=VERDE)
        d.text(((72 + bw) / 2, by + 54), 'Escribinos por WhatsApp', font=f_btn, fill=BLANCO, anchor='mm')
    # pie: logo
    im.paste(icon, (90, 1175), icon)
    im.paste(word, (74, 1256), word)
    spaced(d, (74, 1307), 'GESTORÍA DE CIUDADANÍAS', f_gest, (236, 238, 244), 2.2)
    if cta:
        d.text((1006, 1330), 'Si es ciudadanía italiana, es Zittano.', font=f_small, fill=BRONCE, anchor='rs')
    else:
        aw = f_arrow.getlength('→')
        d.text((1004, 1331), '→', font=f_arrow, fill=BRONCE, anchor='rs')
        d.text((1004 - aw - 8, 1330), 'Deslizá', font=f_desl, fill=BRONCE, anchor='rs')
    return im


SLIDES = []


def fit_sizes():
    global TITLE_SIZE, ITAL_SIZE
    m = max(ImageFont.truetype(TITLE_TTF, 100).getlength(l, features=NOLIG) for sl in SLIDES for l in sl[1])
    TITLE_SIZE = min(110, int(900 * 100 / m))
    ITAL_SIZE = round(TITLE_SIZE * 1.1)


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    name = os.path.splitext(os.path.basename(src))[0]
    for p in json.load(open(src, encoding='utf-8')):
        SLIDES.append((p['tag'], p['lineas'], p['dorada'], p['bajada'], p.get('cta', False)))
    fit_sizes()
    os.makedirs(out, exist_ok=True)
    for i, s in enumerate(SLIDES, 1):
        assert '¿' not in ' '.join([s[0], *s[1], s[2], s[3]]), 'En Zittano no se usa el signo de apertura'
        slide(*s).save(f'{out}/{name}-{i}.png')
    print('ok', name, len(SLIDES), 'título', TITLE_SIZE)

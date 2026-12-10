"""Desenho mestre, versões, parâmetros e exportação vetorial da SOS Imóveis."""

import json
from functools import lru_cache
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image
from reportlab.pdfgen.canvas import Canvas
import fitz

ROOT = Path(__file__).resolve().parents[1]
BRAND = 'SOS Imóveis'
DESCRIPTOR = 'Imobiliária • Reformas • Manutenção'
DATE = '10/12/2026'
P = {'telha': '#A42537', 'grafite': '#211F1E', 'cal': '#F6F1E9', 'areia': '#E6DBCE',
     'cinza': '#57504A', 'branco': '#FFFFFF', 'preto': '#000000'}
SVG = 'http://www.w3.org/2000/svg'
FONT = ROOT / '05-tipografia/InstrumentSans-Variavel.ttf'
# Duas massas fechadas. Coordenadas no gabarito de 96 × 96.
PORTICO = (
    'M6 88V27Q6 24 8.2 21.8L20.8 9.2Q22 8 24 8H88Q90 8 90 10V26Q90 28 88 28H28Q26 28 26 30V88Q26 90 24 90H8Q6 90 6 88Z',
    'M40 52Q40 50 42 49.55L87.6 39.5Q90 39 90 41.45V88Q90 90 88 90H42Q40 90 40 88Z',
)
ALT = ('M6 20L34 8V31L6 43Z', 'M6 52L62 28V51L6 75Z', 'M30 90V68L90 42V65Z')
ICONS = {
    'imobiliaria': '<path d="M5 20V8l7-4 7 4v12H5Zm5 0v-6h4v6"/>',
    'reformas': '<path d="M4 5h13v5H4zM17 7.5h3v5h-8v3M10.5 15h3v5h-3z"/>',
    'manutencao': '<path d="M14.8 4.5a5 5 0 0 0-5.5 6.7l-5 5a2.1 2.1 0 0 0 3 3l5-5a5 5 0 0 0 6.7-5.5l-3.1 3.1-2.6-2.6z"/>',
    'area': '<path d="M5 4h15v15H5zM9 4v3m4-3v3m4-3v3M5 9h3m-3 4h3m-3 4h3"/>',
    'quartos': '<path d="M4 17V7m16 10v-5a2 2 0 0 0-2-2H9v5m-5 0h16M5 12h4M5 20v-3m14 3v-3"/>',
    'banheiros': '<path d="M5 14h14v2a4 4 0 0 1-4 4H9a4 4 0 0 1-4-4v-2zm10 0V6a2 2 0 0 1 4 0v2"/>',
    'vagas': '<path d="M4 16v-4l2-5h12l2 5v4H4zm2 0v3m12-3v3M4 12h16M8 14h.1m7.9 0h.1"/>',
    'seta': '<path d="M5 12h14m-5-5 5 5-5 5"/>',
    'contato': '<path d="M20 11.5a7 7 0 0 1-7 7H5l1.2-3a7 7 0 1 1 13.8-4ZM9 11h.1m3.9 0h.1m3.9 0h.1"/>',
}
MINS = {'principal': (120, 30), 'horizontal': (152, 38), 'vertical': (100, 25),
        'logotipo': (108, 27), 'simbolo': (20, 7), 'com-descritor': (320, 80)}
SPECS = {
    'principal': (234, 82), 'horizontal': (279, 49), 'vertical': (140, 177),
    'logotipo': (211, 34), 'simbolo': (84, 82), 'com-descritor': (234, 106),
}
MODES = {
    'positiva': (P['telha'], P['grafite']), 'negativa': (P['branco'], P['branco']),
    'mono': (P['preto'], P['preto']),
}
VARIANTS = {
    f'{layout}-{mode}': (layout, mode) for layout in SPECS for mode in MODES
}
VARIANTS.update({'reduzida': ('simbolo', 'positiva'), 'simbolo-telha': ('simbolo', 'positiva'),
                 'marca-dagua': ('simbolo', 'marca-dagua'), 'avatar': ('avatar', 'negativa'),
                 'favicon': ('favicon', 'negativa')})


def write(rel, value):
    file = ROOT / rel
    file.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(value, bytes):
        file.write_bytes(value)
    else:
        file.write_text(value, encoding='utf-8', newline='\n')
    return file


@lru_cache(maxsize=None)
def glyphs(weight):
    return instantiateVariableFont(TTFont(FONT), {'wght': weight, 'wdth': 100}).getGlyphSet()


def lettering(text, x, y, width, height, weight=700, tracking=0):
    face = glyphs(weight)
    cmap = face.font.getBestCmap()
    outlines, bounds, cursor = [], [], 0
    for char in text:
        glyph = face[cmap[ord(char)]]
        bbox = BoundsPen(face)
        glyph.draw(bbox)
        if bbox.bounds:
            x1, y1, x2, y2 = bbox.bounds
            outlines.append((glyph, cursor))
            bounds.append((x1 + cursor, y1, x2 + cursor, y2))
        cursor += glyph.width + tracking
    bx = min(b[0] for b in bounds)
    by = max(b[3] for b in bounds)
    sx = width / (max(b[2] for b in bounds) - bx)
    sy = height / (by - min(b[1] for b in bounds))
    ds = []
    for glyph, shift in outlines:
        pen = SVGPathPen(face, ntos=lambda v: f'{v:.3f}'.rstrip('0').rstrip('.') if abs(v) > .0005 else '0')
        glyph.draw(TransformPen(pen, (sx, 0, 0, -sy, x + (shift - bx) * sx, y + by * sy)))
        ds.append(pen.getCommands())
    return ds


def transformed(d, matrix):
    pen = SVGPathPen(None, ntos=lambda v: f'{v:.3f}'.rstrip('0').rstrip('.') if abs(v) > .0005 else '0')
    parse_path(d, TransformPen(pen, matrix))
    return pen.getCommands()


def mark(x=0, y=0, w=84, color=None, alternate=False):
    f = w / 84
    return [(transformed(d, (f, 0, 0, f, x - f * 6, y - f * 8)), color or P['telha'], 'simbolo') for d in (ALT if alternate else PORTICO)]


@lru_cache(maxsize=None)
def shapes(layout, mode='positiva'):
    s, t = MODES.get(mode, MODES['positiva'])
    if layout in {'avatar', 'favicon'}:
        n = 256
        if layout == 'avatar':
            paper = f'M0 0H{n}V{n}H0Z'
            width = 129
        else:
            paper = 'M28 0H228Q256 0 256 28V228Q256 256 228 256H28Q0 256 0 228V28Q0 0 28 0Z'
            width = 172
        return ((n, n), [(paper, P['telha'], 'fundo')] + mark((n - width) / 2, (n - width * 82 / 84) / 2, width, s))
    if layout == 'simbolo':
        return SPECS[layout], mark(color=t if mode == 'marca-dagua' else s)

    def words(x1, y1, w1, h1, x2, y2, w2, h2, caps):
        return [(p, t, 'nome-sos') for p in lettering('SOS', x1, y1, w1, h1, 700, -23)] + [
            (p, t, 'nome-imoveis') for p in lettering('IMÓVEIS' if caps else 'Imóveis', x2, y2, w2, h2, 650, 85 if caps else -18)]
    if layout in ('principal', 'com-descritor'):
        paths = mark(color=s) + words(104, 1, 130, 52, 105, 61, 129, 21, True)
        if layout == 'com-descritor':
            paths += [(p, t, 'descritor') for p in lettering(DESCRIPTOR, 0, 95, 234, 11, 600, 14)]
    elif layout == 'vertical':
        paths = mark(20, 0, 100, s) + words(0, 112, 140, 44, 1, 164, 138, 13, True)
    elif layout == 'horizontal':
        paths = mark(0, 0, 50, s) + words(65, 7, 79, 36, 154, 7, 125, 36, False)
    else:
        paths = words(0, 0, 75, 34, 85, 0, 126, 34, False)
    return SPECS[layout], paths


def vector(paths, opacity=1, named=True):
    groups = {}
    for d, color, name in paths:
        groups.setdefault(name, []).append(f'<path fill="{color}" d="{d}"/>')
    alpha = '' if opacity == 1 else f' opacity="{opacity}"'
    return ''.join((f'<g id="{name}"{alpha}>' if named else f'<g{alpha}>') + ''.join(items) + '</g>' for name, items in groups.items())


def svg(w, h, drawing, title, units='', px=None):
    width, height = px or (w, h)
    return (f'<svg xmlns="{SVG}" width="{width}{units}" height="{height}{units}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="titulo">'
            f'<title id="titulo">{escape(title)}</title>{drawing}</svg>\n')


def logo(layout='principal', mode='positiva', label=None):
    (w, h), paths = shapes(layout, mode)
    return svg(w, h, vector(paths, .12 if mode == 'marca-dagua' else 1), label or BRAND)


def inline_logo(layout, mode):
    (w, h), paths = shapes(layout, mode)
    params = f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{BRAND}"'
    return f'<svg {params}>{vector(paths, .12 if mode == "marca-dagua" else 1, named=False)}</svg>'


def icon(name, color=None):
    return svg(24, 24, f'<g fill="none" stroke="{color or P["grafite"]}" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>', name.title())


class PDFPath:
    def __init__(self, path):
        self.path = path
        self.current = 0, 0

    def moveTo(self, pos):
        self.path.moveTo(*pos)
        self.current = pos

    def lineTo(self, pos):
        self.path.lineTo(*pos)
        self.current = pos

    def qCurveTo(self, control, end):
        x0, y0 = self.current
        x1, y1 = control
        x2, y2 = end
        self.curveTo((x0 + 2 * (x1 - x0) / 3, y0 + 2 * (y1 - y0) / 3),
                     (x2 + 2 * (x1 - x2) / 3, y2 + 2 * (y1 - y2) / 3), end)

    def curveTo(self, a, b, c):
        self.path.curveTo(*a, *b, *c)
        self.current = c

    def closePath(self):
        self.path.close()

    def endPath(self):
        pass


def export_pdf(file, dims, data, mode):
    w, h = dims
    file.parent.mkdir(parents=True, exist_ok=True)
    doc = Canvas(str(file), pagesize=dims, invariant=1, pageCompression=1)
    doc.setTitle(BRAND + ' | ' + file.stem)
    doc.translate(0, h)
    doc.scale(1, -1)
    for d, color, name in data:
        path = doc.beginPath()
        parse_path(d, PDFPath(path))
        doc.setFillColor(color)
        doc.setFillAlpha(.12 if mode == 'marca-dagua' else 1)
        doc.drawPath(path, fill=1, stroke=0, fillMode=1)
    doc.showPage()
    doc.save()


def raster(pdf, width):
    with fitz.open(pdf) as doc:
        page = doc[0]
        scale = width / page.rect.width
        pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=True)
        # PNG espera cores sem pré-multiplicação. O encoder MuPDF normaliza a alfa.
        from io import BytesIO
        img = Image.open(BytesIO(pix.tobytes('png'))).convert('RGBA')
        if img.width != width:
            img = img.crop((0, 0, width, img.height))
        return img


def luminance(color):
    srgb = (int(color[i:i + 2], 16) / 255 for i in (1, 3, 5))
    lin = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in srgb]
    return sum(c * m for c, m in zip(lin, (.2126, .7152, .0722)))


def contrast(a, b):
    dark, light = sorted((luminance(P.get(a, a)), luminance(P.get(b, b))))
    return round((light + .05) / (dark + .05), 2)


COMBOS = [('grafite', 'cal'), ('telha', 'cal'), ('branco', 'telha'), ('branco', 'grafite'),
          ('cinza', 'cal'), ('telha', 'areia'), ('telha', 'grafite')]


def tokens():
    roles = {'telha': 'Símbolo, destaque e fundos de marca', 'grafite': 'Texto principal, fundo escuro',
             'cal': 'Fundo editorial claro', 'areia': 'Apoio, linhas e superfícies', 'cinza': 'Texto secundário sobre fundo claro',
             'branco': 'Papel e negativo', 'preto': 'Produção em uma tinta'}
    return {'nome': BRAND, 'versao': '1.0', 'estado_criativo': 'proposta', 'descritor_proposto': DESCRIPTOR,
            'cores': {k: {'hex': v, 'rgb': [int(v[i:i + 2], 16) for i in (1, 3, 5)], 'funcao': roles[k]} for k, v in P.items()},
            'contraste_srgb': [{'texto': a, 'fundo': b, 'razao': contrast(a, b)} for a, b in COMBOS],
            'tipografia': {'principal': 'Instrument Sans', 'pesos_css': [400, 500, 600, 700], 'office': 'Arial', 'entrelinha_corpo': 1.5},
            'composicao': {'unidade_protecao': '20/82 da altura do símbolo na assinatura', 'grade_web_px': 8,
                            'margem_web_px': {'celular': 24, 'desktop': 64}, 'largura_conteudo_web_px': 1200,
                            'margem_feed_px': 68, 'story_area_essencial_px': [72, 269, 1008, 1248]},
            'variantes': {k: {'vista': SPECS[k], 'min_largura_px': v[0], 'min_largura_mm_preliminar': v[1]} for k, v in MINS.items()}}


def export():
    write('brand-tokens.json', json.dumps(tokens(), ensure_ascii=False, indent=2) + '\n')
    write('02-marca-mestre/sos-imoveis-mestre-v1.svg', logo('principal', 'positiva', 'SOS Imóveis | Mestre vetorial'))
    write('02-marca-mestre/sos-imoveis-mestre-com-descritor.svg', logo('com-descritor'))
    write('01-estrategia-e-direcao/alternativa-01-vaos-em-sequencia.svg',
          svg(*SPECS['principal'], vector(mark(color='#935039', alternate=True) + shapes('principal')[1][2:]), 'SOS Imóveis | Estudo alternativo'))
    for name, (layout, mode) in VARIANTS.items():
        w, h = dims = shapes(layout, mode)[0]
        code = 'sos-' + name
        write(f'19-exportacoes/svg/{code}.svg', logo(layout, mode))
        pdf = ROOT / f'19-exportacoes/pdf/{code}.pdf'
        export_pdf(pdf, dims, shapes(layout, mode)[1], mode)
        widths = (512, 1024, 2048, 4096) if name in {'principal-positiva', 'principal-negativa', 'horizontal-positiva', 'com-descritor-positiva', 'simbolo-telha'} else (1024,)
        if name in ('avatar', 'favicon'):
            widths = (16, 32, 48, 180, 192, 512) if name == 'favicon' else (512, 1024)
        for size in widths:
            img = raster(pdf, size)
            out = ROOT / '19-exportacoes/png' / f'{code}-{size}.png'
            out.parent.mkdir(parents=True, exist_ok=True)
            img.save(out, optimize=size <= 2048)
            if size == 1024:
                web = ROOT / '19-exportacoes/webp' / f'{code}-{size}.webp'
                web.parent.mkdir(exist_ok=True)
                img.save(web, lossless=True, method=4)
                if name in {'principal-positiva', 'horizontal-positiva', 'principal-negativa'}:
                    bg = 'telha' if name.endswith('negativa') else 'cal'
                    board = Image.new('RGB', (size + 160, img.height + 160), P[bg])
                    board.paste(img, (80, 80), img)
                    board.save(out.parent / f'{code}-fundo-{bg}.png', optimize=True)

    favicon = ROOT / '19-exportacoes/png/sos-favicon-512.png'
    ico = ROOT / '19-exportacoes/outros-formatos/sos-favicon.ico'
    ico.parent.mkdir(exist_ok=True)
    with Image.open(favicon) as img:
        img.save(ico, sizes=[(16, 16), (32, 32), (48, 48)])
    for k in ICONS:
        write(f'06-elementos-graficos/icones/{k}.svg', icon(k))
    grid = ''.join(f'<g transform="translate({i * 94} {j * 94})">{vector(mark(2, 2, 78, P["areia"]), named=False)}</g>'
                   for j in range(3) for i in range(5))
    write('06-elementos-graficos/padrao-porticos.svg', svg(470, 282, grid, 'Padrão de pórticos'))
    write('06-elementos-graficos/moldura-fotografia.svg', svg(1200, 720,
          '<path d="M30 215V68l38-38h220M1170 510v180H925" stroke="#F6F1E9" stroke-width="4" fill="none"/>', 'Moldura para fotografias'))
    return len(VARIANTS)


if __name__ == '__main__':
    print(f'{export()} versões geradas.')


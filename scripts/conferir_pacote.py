"""Verificações estruturais e geração de folhas de contato, sem chamar serviços externos."""

import argparse
import json
import math
import re
import zipfile
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlparse
from xml.etree import ElementTree as ET

import fitz
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont, ImageOps

from marca import FONT, ROOT, SVG, contrast

HTML_LINK = re.compile(r'\b(?:href|src)="([^"]+)"')
MANUAL = '18-manual/manual-identidade-visual-sos-imoveis-v1.pdf'
ISSUES = []
RESULTS = {}


def require(ok, clue):
    if not ok:
        ISSUES.append(clue)


def assets():
    svg_files = sorted(ROOT.rglob('*.svg'))
    pdf_files = sorted(ROOT.rglob('*.pdf'))
    raster = [p for p in ROOT.rglob('*') if p.suffix in ('.png', '.jpg', '.webp', '.ico')]
    master = [p for p in svg_files if p.parent.name == 'svg' and p.parent.parent.name == '19-exportacoes']
    master += list((ROOT / '02-marca-mestre').glob('*.svg'))
    shape_sizes = {}
    for p in svg_files:
        try:
            root = ET.parse(p).getroot()
        except ET.ParseError as e:
            ISSUES.append(f'{p.name}: {e}')
            continue
        ids = [n.attrib['id'] for n in root.iter() if 'id' in n.attrib]
        require(len(ids) == len(set(ids)), f'IDs repetidos: {p.relative_to(ROOT)}')
        require(root.tag == f'{{{SVG}}}svg', f'Raiz SVG inválida: {p.name}')
        if p in master:
            types = Counter(n.tag.split('}')[-1] for n in root.iter())
            require(not set(types) - {'svg','title','g','path'}, p.name + ': formas vetoriais com conteúdo adicional')
            require(types['path'] > 0, p.name + ': vazio')
            require(all(re.search(r'[Zz]\s*$', el.attrib['d']) for el in root.iter(f'{{{SVG}}}path')),
                    p.name + ': contorno sem fechamento')
            shape_sizes[p.name] = [int(v) for v in root.attrib['viewBox'].split()[2:]]
    for p in pdf_files:
        with fitz.open(p) as f:
            require(f.page_count > 0, f'PDF sem páginas: {p.name}')
            require(all(len(page.get_text().strip()) > 0 or page.get_drawings() or page.get_images() for page in f),
                    f'PDF com página vazia: {p.relative_to(ROOT)}')
            if p.parent.name == 'pdf' and p.parent.parent.name == '19-exportacoes':
                require(len(f) == 1 and not f[0].get_images() and f[0].get_drawings(), p.name + ': PDF da marca sem vetor puro')
    for p in raster:
        with Image.open(p) as im:
            im.load()
            if p.parent.name == 'png' and p.parent.parent.name == '19-exportacoes' and '-fundo-' not in p.name:
                target = int(p.stem.rsplit('-', 1)[-1])
                require(im.width == target and im.mode == 'RGBA', f'Medida ou alfa: {p.name}')
            if p.suffix == '.ico':
                require(im.ico.sizes() == {(16,16), (32,32), (48,48)}, f'Ícones incompletos: {p.name}')
    RESULTS.update(svg=len(svg_files), svg_marca=len(master), pdf=len(pdf_files), raster=len(raster), marcas_dimensoes=shape_sizes)


def references():
    paths = sorted(ROOT.rglob('*.html'))
    for p in paths:
        source = p.read_text(encoding='utf-8')
        for link in HTML_LINK.findall(source):
            u = urlparse(link)
            if u.scheme or not u.path or u.path == '/':
                continue
            file = (p.parent / unquote(u.path)).resolve()
            require(file.exists(), f'Referência ausente: {p.relative_to(ROOT)} → {link}')
    RESULTS['html'] = len(paths)


def type_color():
    f = TTFont(ROOT / '05-tipografia/InstrumentSans-Variavel.ttf')
    cmap = f.getBestCmap()
    sample = 'SOS Imóveis áàãâéêíóôõúç ÁÀÃÂÉÊÍÓÔÕÚÇ 0123456789 R$ •'
    require(all(ord(c) in cmap for c in sample), 'Acentos e números na Instrument Sans')
    with fitz.open(ROOT / MANUAL) as manual:
        require('m²' in manual[15].get_text(), 'Algarismo sobrescrito no PDF com fonte substituta')
    combos = [('grafite','cal'),('telha','cal'),('branco','telha'),('branco','grafite'),('cinza','cal'),('telha','areia')]
    for a, b in combos:
        require(contrast(a,b) >= 4.5, f'Contraste de texto regular: {a}/{b}')
    RESULTS['contraste'] = {f'{a}/{b}': contrast(a,b) for a,b in combos}


def office_docs():
    docs = sorted(ROOT.rglob('*.docx'))
    for src in docs:
        with zipfile.ZipFile(src) as zipf:
            require(zipf.testzip() is None, 'ZIP Word inválido: ' + src.name)
            root = ET.fromstring(zipf.read('word/document.xml'))
            texts = [el.text for el in root.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t') if el.text]
            require(any('[' in t and ']' in t for t in texts), 'Campos de modelo ausentes: ' + src.name)
        with fitz.open(src.with_suffix('.pdf')) as proof:
            require(len(proof) == 1, 'Paginação Word: ' + src.name)
            require('SOS IMÓVEIS' in proof[0].get_text(), 'Rodapé Word: ' + src.name)
    RESULTS['docx'] = len(docs)


def browser_reports(logdir):
    for name in ('render-artes.json','render-manual.json'):
        report = json.loads((logdir / name).read_text(encoding='utf-8'))
        for item in report:
            require(not item.get('bounds') and not item.get('broken') and not item.get('links'), str(item))
            if 'scroll' in item:
                require(item['scroll'] <= item['width'], 'Overflow externo: ' + item['file'])
            for page in item.get('pages', []):
                require(page['scroll'] <= page['height'] + 1, f'{item["file"]} excedente na página {page["page"]}')
                if page['footer'] is not None:
                    require(page['content'] <= page['footer'] - 5, f'{item["file"]} sobreposição na página {page["page"]}')
        RESULTS[name] = len(report)


def art_checks():
    jobs = json.loads((ROOT / 'scripts/artes.json').read_text(encoding='utf-8'))
    for j in jobs:
        dst = ROOT / j['arquivo']
        require(dst.exists(), 'Arte ausente: ' + j['arquivo'])
        if 'mm' in j:
            with fitz.open(dst) as doc:
                dims = [doc[0].rect.width * 25.4 / 72, doc[0].rect.height * 25.4 / 72]
                require(len(doc) == 1 and all(abs(a-b)<.35 for a,b in zip(dims,j['mm'])), f'Dimensão física {dims} vs {j["mm"]}: {dst.name}')
                require(not doc[0].get_images(), 'Raster em arte física: ' + dst.name)
        else:
            with Image.open(dst) as im:
                require(im.size == (j['largura'],j['altura']), f'Tamanho de imagem: {dst.name}')
    file = ROOT / '11-redes-sociais/facebook/capa-pagina-851x315.jpg'
    RESULTS['capa_fb_bytes'] = file.stat().st_size
    require(file.stat().st_size < 100_000, 'Otimização da capa Facebook')
    web_ico = (ROOT/'16-site-e-sistema/icones/favicon.ico').read_bytes()
    require(web_ico == (ROOT/'19-exportacoes/outros-formatos/sos-favicon.ico').read_bytes(), 'Ícones do site divergentes')
    RESULTS['artes'] = len(jobs)


def contact_sheet(images, file, cols=2, tw=540, th=390):
    rows = math.ceil(len(images) / cols)
    sheet = Image.new('RGB', (cols*tw, rows*th), '#E5DCD1')
    labels = ImageDraw.Draw(sheet)
    font = ImageFont.truetype(str(FONT), 13)
    for i, (label, image) in enumerate(images):
        tile = ImageOps.contain(image.convert('RGB'), (tw-20,th-38))
        xo = i % cols * tw
        yo = i // cols * th
        sheet.paste(tile, (xo + (tw-tile.width)//2, yo+26+(th-38-tile.height)//2))
        labels.text((xo+14,yo+8), label[:48], fill='#211F1E', font=font)
    sheet.save(file, quality=91)


def doc_pages(directory):
    with fitz.open(ROOT / MANUAL) as doc:
        require(len(doc) == 30, f'Manual deveria ter 30 páginas, achadas {len(doc)}')
        require(len(doc[1].get_links()) >= 10, 'Sumário do manual sem links')
        for start in range(0, len(doc), 6):
            pages = []
            for i in range(start, min(start + 6, len(doc))):
                p = doc[i]
                if i:
                    require(f'{i+1:02d} / 30' in p.get_text(), f'Rodapé da página {i+1}')
                pix = p.get_pixmap(matrix=fitz.Matrix(1.35, 1.35), alpha=False)
                img = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
                img.save(directory / f'manual-{i+1:02d}.png')
                pages.append((f'MANUAL {i+1:02d}', img))
            contact_sheet(pages, directory / f'manual-{start+1:02d}-contato.jpg', 2, 600, 430)
        RESULTS['manual_paginas'] = len(doc)
    for group, files in (
        ('word', sorted(p for p in ROOT.rglob('*.docx'))),
        ('apresentacoes', sorted(list((ROOT/'10-apresentacoes').glob('*.pdf'))+list((ROOT/'07-imobiliaria/oportunidades').glob('*.pdf')))),
        ('fisicos', sorted(ROOT / j['arquivo'] for j in json.loads((ROOT/'scripts/artes.json').read_text(encoding='utf8')) if j.get('mm'))),
    ):
        pages = []
        for file in files:
            with fitz.open(file.with_suffix('.pdf')) as doc:
                for i, p in enumerate(doc, 1):
                    pix = p.get_pixmap(matrix=fitz.Matrix(min(1,550/p.rect.width),min(1,550/p.rect.width)), alpha=False)
                    img = Image.frombytes('RGB', (pix.width,pix.height),pix.samples)
                    title = file.stem[:49] + f'  p{i}'
                    pages.append((title,img))
        for start in range(0,len(pages),8):
            contact_sheet(pages[start:start+8],directory/f'{group}-{start+1:02d}-contato.jpg', 2, 570, 418)
        RESULTS[group+'_paginas'] = len(pages)
    pack = json.loads((ROOT / 'scripts/artes.json').read_text(encoding='utf-8'))
    images = [(j['titulo'], Image.open(ROOT/j['arquivo'])) for j in pack if j['arquivo'].endswith(('.png','.jpg'))]
    for start in range(0,len(images),12):
        contact_sheet(images[start:start+12],directory/f'artes-{start+1:02d}-contato.jpg', 4, 306, 350)


def main(directory):
    directory.mkdir(exist_ok=True, parents=True)
    assets()
    references()
    type_color()
    office_docs()
    browser_reports(directory)
    art_checks()
    doc_pages(directory)
    RESULTS['problemas'] = ISSUES
    (directory/'validacao-estrutural.json').write_text(json.dumps(RESULTS,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in RESULTS.items() if k!='marcas_dimensoes'},ensure_ascii=True,indent=2))
    if ISSUES:
        raise SystemExit(1)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('directory', type=Path)
    main(parser.parse_args().directory)


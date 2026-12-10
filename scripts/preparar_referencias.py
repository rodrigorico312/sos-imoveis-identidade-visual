"""Prepara os recursos de origem sem modificar os arquivos da empresa."""

import hashlib
import json
import re
import sys
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / '00-briefing-e-referencias'
TYPE = ROOT / '05-tipografia'
IMAGE_NAMES = {
    'imovel': 'exec-cee1e6c4-3b20-4b37-ba6c-2e52866d8439.png',
    'reforma': 'exec-fac7d2b1-1727-43f7-9e76-bf8fbf45cb9e.png',
    'manutencao': 'exec-182f60bc-0fe9-435b-8bfb-6e0cb0f46f42.png',
}


def download(url, agent='SOS-Brand-Assets/1.0'):
    request = urllib.request.Request(url, headers={'User-Agent': agent})
    with urllib.request.urlopen(request, timeout=35) as response:
        return response.read()


def fonts():
    repo = 'https://raw.githubusercontent.com/google/fonts/main/ofl/instrumentsans/'
    css_url = 'https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400..700&display=swap'
    agent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
    css = download(css_url, agent).decode()
    sources = {'InstrumentSans-Variavel.ttf': repo + 'InstrumentSans%5Bwdth%2Cwght%5D.ttf', 'OFL-InstrumentSans.txt': repo + 'OFL.txt'}
    for block in re.finditer(r'/\* ([\w-]+) \*/\s*(@font-face\s*\{[^}]+\})', css):
        subset, style = block.groups()
        if subset in ('latin', 'latin-ext'):
            url = re.search(r'url\((https://fonts\.gstatic\.com/[^)]+)\)', style)[1]
            name = f'instrument-sans-{subset}.woff2'
            sources[f'web/{name}'] = url
            css = css.replace(url, './' + name)
    if 'web/instrument-sans-latin.woff2' not in sources:
        raise RuntimeError('Subconjunto Latin não localizado na distribuição oficial.')
    for name, url in sources.items():
        file = TYPE / name
        file.parent.mkdir(parents=True, exist_ok=True)
        if not file.exists():
            file.write_bytes(download(url))
    web_css = '\n\n'.join(m[0] for m in re.finditer(r'/\* latin(?:-ext)? \*/\s*@font-face\s*\{[^}]+\}', css))
    (TYPE / 'web/fontes.css').write_text(web_css + '\n', encoding='utf-8')
    manifest = [{'arquivo': name, 'origem': url, 'sha256': hashlib.sha256((TYPE / name).read_bytes()).hexdigest()} for name, url in sources.items()]
    (TYPE / 'procedencia-fontes.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')


def photos(generated, historical):
    photo_dir = REF / 'fotografias-ilustrativas'
    photo_dir.mkdir(parents=True, exist_ok=True)
    for name, original in IMAGE_NAMES.items():
        with Image.open(generated / original) as photo:
            photo.convert('RGB').save(photo_dir / f'{name}-simulacao.jpg', quality=90, optimize=True)
    before = REF / 'marca-anterior'
    before.mkdir(exist_ok=True)
    with Image.open(historical / 'sos-logo-original.jpeg') as photo:
        # Recorte da área da marca, antes da linha de contato, para uso comparativo.
        photo.crop((201, 308, 824, 1064)).save(before / 'original-recorte.jpg', quality=92)
    for name, target in (('sos-logo-redesign-2026-07-22.png', 'assinatura-digital-2026.png'), ('sos-mark-redesign-2026-07-22.png', 'simbolo-digital-2026.png')):
        (before / target).write_bytes((historical / name).read_bytes())


if __name__ == '__main__':
    fonts()
    if len(sys.argv) == 3:
        photos(Path(sys.argv[1]), Path(sys.argv[2]))

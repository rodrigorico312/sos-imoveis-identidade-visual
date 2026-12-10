"""Copia as provas verificadas do Word e gera retratos para o manual."""

import argparse
import shutil
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[1]
PREVIEWS = {'ficha-de-imovel', 'ordem-de-servico', 'orcamento-de-reforma', 'relatorio-fotografico'}


def prepare(directory):
    prev = ROOT / '17-mockups-e-previas/documentos'
    prev.mkdir(exist_ok=True, parents=True)
    for doc in sorted(ROOT.rglob('*.docx')):
        pdf = directory / (doc.stem + '.pdf')
        with fitz.open(pdf) as out:
            print(f'{doc.stem}: {len(out)} página(s)')
            for index, page in enumerate(out, 1):
                page.get_pixmap(matrix=fitz.Matrix(1.25, 1.25), alpha=False).save(directory / f'{doc.stem}-{index}.png')
            if doc.stem in PREVIEWS:
                out[0].get_pixmap(matrix=fitz.Matrix(1.15, 1.15), alpha=False).save(prev / f'{doc.stem}.png')
        shutil.copyfile(pdf, doc.with_suffix('.pdf'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('directory', type=Path)
    prepare(parser.parse_args().directory)


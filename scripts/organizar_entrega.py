"""Indexa o pacote e valida o ZIP pela comparação de conteúdo com a pasta."""

import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

import fitz
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MAP = 'mapa-dos-arquivos.csv'
PACK = ROOT.parent / 'SOS-Imoveis-identidade-visual-v1.zip'
SECTIONS = {
    '00-briefing-e-referencias': 'Pesquisa, materiais históricos e referência fotográfica',
    '01-estrategia-e-direcao': 'Revisão do conceito, do portfólio e dos textos',
    '02-marca-mestre': 'Edição da geometria e derivação de novas aplicações',
    '04-cores': 'Consulta e reprodução da paleta',
    '05-tipografia': 'Instalação, uso web e procedência da família tipográfica',
    '06-elementos-graficos': 'Ícones, moldura e padrão de apoio',
    '07-imobiliaria': 'Apresentação de imóveis e atendimento imobiliário',
    '08-reformas-e-manutencao': 'Contratação, execução e registro dos serviços',
    '09-papelaria': 'Correspondência, cartão, envelope, pasta e assinatura de e-mail',
    '10-apresentacoes': 'Apresentações para atendimento e divulgação institucional',
    '11-redes-sociais': 'Perfis, capas, publicações e conteúdo vertical',
    '12-uniformes': 'Identificação pessoal, atendimento e execução em campo',
    '13-veiculos': 'Identificação de veículo',
    '14-fachada-e-sinalizacao': 'Identificação externa, placas e orientação de percurso',
    '15-brindes': 'Brindes e impressão de pequena área',
    '16-site-e-sistema': 'Composição digital e recursos de implementação futura',
    '17-mockups-e-previas': 'Revisão visual, recorte e simulação',
    '18-manual': 'Consulta e aplicação das regras de identidade',
    '19-exportacoes': 'Aplicação da marca a partir dos formatos exportados',
    '20-controle-de-qualidade': 'Evidências, escopo da conferência e pendências',
    'scripts': 'Geração, renderização, conferência e empacotamento local',
}
VERSION_USES = {
    'principal': 'Assinatura geral em capa, documento e peça institucional',
    'horizontal': 'Assinatura para cabeçalho, faixa e documento',
    'vertical': 'Assinatura central para área estreita',
    'logotipo': 'Nome sem símbolo em composição que já exibe o símbolo',
    'simbolo': 'Símbolo isolado para aplicações compactas',
    'com-descritor': 'Assinatura institucional com as três frentes',
    'reduzida': 'Símbolo na redução e espaços compactos',
    'avatar': 'Imagem de perfil com área segura para recorte circular',
    'favicon': 'Aba, atalho ou ícone de aplicativo',
    'marca-dagua': 'Símbolo translúcido em espaço livre de texto',
}
FORMATS = {
    '.svg': 'SVG', '.pdf': 'PDF', '.png': 'PNG', '.jpg': 'JPG', '.jpeg': 'JPEG', '.webp': 'WebP', '.ico': 'ICO',
    '.docx': 'DOCX', '.html': 'HTML', '.md': 'Markdown', '.txt': 'Texto', '.json': 'JSON', '.csv': 'CSV',
    '.ttf': 'TTF', '.woff2': 'WOFF2', '.css': 'CSS', '.py': 'Python', '.mjs': 'JavaScript', '.eps': 'EPS',
}


def short(num):
    return f'{num:.2f}'.rstrip('0').rstrip('.').replace('.', ',')


def measures(file, ext):
    if ext in ('.png','.jpg','.jpeg','.webp','.ico'):
        with Image.open(file) as image:
            if ext == '.ico':
                return ' / '.join(f'{w} × {h}' for w,h in sorted(image.ico.sizes())) + ' px'
            return f'{image.width} × {image.height} px'
    if ext == '.svg':
        s = ET.parse(file).getroot()
        w,h = s.attrib['width'],s.attrib['height']
        if w.endswith('mm'):
            return f'{w[:-2]} × {h[:-2]} mm'
        return f'{w} × {h} u de vetor'
    if ext == '.pdf':
        with fitz.open(file) as pdf:
            w,h = (v*25.4/72 for v in (pdf[0].rect.width,pdf[0].rect.height))
            return f'{len(pdf)} pág. · {short(w)} × {short(h)} mm'
    if ext == '.docx':
        return 'A4 · 210 × 297 mm'
    if ext == '.eps':
        m = re.search(r'%%BoundingBox:\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)',file.read_text(encoding='latin1'))
        if m:
            x0,y0,x1,y1 = (int(x) for x in m.groups())
            return f'{x1-x0} × {y1-y0} pt'
    return ''


def logo_info(file):
    name = file.stem.removeprefix('sos-')
    key = next((v for v in sorted(VERSION_USES, key=len, reverse=True) if name.startswith(v)), None)
    if key is None:
        return ('Assinatura da SOS', 'Conforme versão')
    background = 'Escuro uniforme' if 'negativa' in name else 'Claro uniforme'
    if key in ('avatar','favicon') or '-fundo-' in name:
        background = 'Fundo incorporado'
    if key == 'marca-dagua':
        background = 'Branco ou Cal, fora de texto'
    return VERSION_USES[key], background


def describe(file, rel, job):
    ext = file.suffix.lower()
    top = rel.split('/')[0]
    group = SECTIONS.get(top, 'Consulta geral e organização')
    editable = 'Sim' if ext in ('.svg','.docx','.html','.md','.txt','.json','.css','.csv','.py','.mjs') else 'Não'
    kind = 'Referência'
    title = file.stem.replace('-', ' ').capitalize()
    bg = 'Conforme composição'
    details = ''
    creative = 'Proposta 1.0'
    application = 'Local, para avaliação'
    if job:
        title, group = job['titulo'], job['uso']
        kind, bg, details = job['status'].title(), job['fundos'], job['observacoes']
        if rel != job['fonte'] and ext == '.pdf':
            kind = 'Prova PDF de arte-base'
        if ext == '.svg' and 'modelo' in job['status']:
            details = 'Texto editável e fotografia substituível. ' + details
    elif top == '19-exportacoes' or top == '02-marca-mestre':
        group,bg = logo_info(file)
        kind = 'Vetorial de aplicação' if ext in ('.svg','.pdf','.eps') else 'Exportação de aplicação'
        if top == '02-marca-mestre':
            kind = 'Fonte vetorial mestre'
    elif top == '00-briefing-e-referencias':
        creative = 'Referência de projeto'
        kind = 'Fotografia ilustrativa' if 'fotografias-ilustrativas' in rel else 'Pesquisa ou documento histórico'
        details = 'Cena fictícia' if 'fotografias-ilustrativas' in rel else ''
    elif ext == '.docx':
        kind, details = 'Modelo Word', 'Preencher dados e conferir paginação no PDF final.'
    elif ext == '.pdf' and file.with_suffix('.docx').exists():
        kind, details = 'Prova PDF do modelo Word', 'Use o DOCX para edição.'
    elif top == '17-mockups-e-previas':
        kind, details = 'Prévia / simulação', 'Verifique o arquivo de aplicação correspondente.'
    elif ext == '.html' and top in ('10-apresentacoes','07-imobiliaria'):
        kind, details = 'Apresentação editável', 'Editar campos, salvar cópia na pasta e exportar PDF.'
    elif ext == '.pdf' and top in ('10-apresentacoes','07-imobiliaria'):
        kind, details = 'Prova PDF de apresentação', 'Use o HTML-fonte para preencher.'
    elif top == '05-tipografia':
        kind = 'Fonte web / desktop' if ext in ('.woff2','.ttf') else 'Instrução e procedência'
        creative = 'Recurso com licença própria'
    elif top == 'scripts' or top == '20-controle-de-qualidade':
        kind, creative = 'Material técnico', 'Registro de execução'
    elif top == '18-manual':
        kind = 'Fonte editável' if ext == '.html' else 'Manual ou prancha'
    elif file.stem.startswith('foto-de-perfil'):
        kind, details = 'Arquivo de aplicação', 'Centralizar símbolo no recorte circular do perfil.'
    elif top == '16-site-e-sistema':
        kind = 'Ativo digital' if ext != '.html' else 'Referência responsiva'
    return [rel, title, group, measures(file,ext), FORMATS.get(ext,ext.lstrip('.').upper()), bg, editable, kind,
            creative, 'Preparado e conferido no escopo do relatório', application, details]


def inventory():
    raw = json.loads((ROOT/'scripts/artes.json').read_text(encoding='utf-8'))
    jobs = {j[key]: j for j in raw for key in ('fonte','arquivo')}
    files = sorted(p for p in ROOT.rglob('*') if p.is_file() and p.name != MAP and '__pycache__' not in p.parts)
    with (ROOT/MAP).open('w',encoding='utf-8-sig',newline='') as f:
        csvout = csv.writer(f, delimiter=';')
        csvout.writerow(['Arquivo','Finalidade','Local de uso','Dimensões','Formato','Fundos aceitos','Editável','Tipo',
                         'Estado criativo','Estado técnico','Estado de aplicação','Observações e dependências'])
        for p in files:
            rel = p.relative_to(ROOT).as_posix()
            csvout.writerow(describe(p,rel,jobs.get(rel)))
        csvout.writerow([MAP,'Inventário do pacote','Consulta geral','','CSV','', 'Sim','Mapa','Registro de execução',
                         'Conferido com ZIP','Local','Contém um registro por arquivo, inclusive este mapa.'])
    return [*files, ROOT/MAP]


def archive(files):
    staged = PACK.with_name(f'.{PACK.stem}.temp.zip')
    expected = {ROOT.name + '/' + p.relative_to(ROOT).as_posix(): p for p in files}
    with ZipFile(staged,'w',compression=ZIP_DEFLATED,compresslevel=7) as z:
        for name,p in sorted(expected.items()):
            z.write(p,name)
    with ZipFile(staged) as z:
        assert z.testzip() is None
        assert len(z.namelist()) == len(expected)
        assert set(z.namelist()) == set(expected)
        for name,p in expected.items():
            assert hashlib.sha256(z.read(name)).digest() == hashlib.sha256(p.read_bytes()).digest(), name
    with (ROOT/MAP).open(encoding='utf-8-sig',newline='') as f:
        rows = {ROOT.name + '/' + r['Arquivo'] for r in csv.DictReader(f,delimiter=';')}
        assert rows == set(expected)
    staged.replace(PACK)
    print(json.dumps({'arquivos':len(files),'zip':str(PACK),'bytes':PACK.stat().st_size,
                      'sha256':hashlib.sha256(PACK.read_bytes()).hexdigest()},ensure_ascii=True,indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--somente-mapa', action='store_true')
    files = inventory()
    if parser.parse_args().somente_mapa:
        print(f'{len(files)} entradas no mapa.')
    else:
        archive(files)


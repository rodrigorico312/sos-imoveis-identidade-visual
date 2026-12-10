"""Artes editáveis para imóveis, canais digitais, papelaria e aplicações físicas."""

import base64
import json
import re
from html import escape as html
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

from marca import BRAND, DESCRIPTOR, P, ROOT, SPECS, icon, logo, mark, shapes, svg, vector, write

TELHA, GRAFITE, CAL, AREIA, CINZA, BRANCO = [P[k] for k in ('telha', 'grafite', 'cal', 'areia', 'cinza', 'branco')]
JOBS = []
PHOTO = ROOT / '00-briefing-e-referencias/fotografias-ilustrativas'
TYPE = ROOT / '05-tipografia'


def data(file, mime):
    return f'data:{mime};base64,' + base64.b64encode(file.read_bytes()).decode()


def fonts():
    css = (TYPE / 'web/fontes.css').read_text(encoding='utf-8')
    for file in (TYPE / 'web').glob('*.woff2'):
        css = css.replace('./' + file.name, data(file, 'font/woff2'))
    return f'<style>{css}\ntext{{font-family:"Instrument Sans",Arial,sans-serif}}</style>'


def rect(x, y, w, h, color, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" {extra}/>'


def line(x, y, x2, y2, color=AREIA, weight=2):
    return f'<path d="M{x} {y}L{x2} {y2}" stroke="{color}" stroke-width="{weight}"/>'


def text(x, y, value, size, color=GRAFITE, weight=600, space=0, anchor='start', attrs=''):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" '
            f'letter-spacing="{space}" text-anchor="{anchor}" {attrs}>{escape(value)}</text>')


def wordlines(x, y, values, size, step, color=GRAFITE, weight=700):
    return ''.join(text(x, y + i * step, part, size, color, weight, -.025 * size) for i, part in enumerate(values))


def lock(x, y, width, kind='horizontal', mode='positiva'):
    (w, _), paths = shapes(kind, mode)
    scale = width / w
    return f'<g transform="translate({x} {y}) scale({scale})">{vector(paths)}</g>'


def picture(name, x, y, w, h):
    src = data(PHOTO / f'{name}-simulacao.jpg', 'image/jpeg')
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" href="{src}"/>'


def icon_at(name, x, y, width, color=GRAFITE):
    drawing = icon(name, color)
    paths = drawing.split('</title>', 1)[1].removesuffix('</svg>\n')
    return f'<g transform="translate({x} {y}) scale({width / 24})">{paths}</g>'


def label(x, y, s, color=TELHA, size=24):
    return text(x, y, s.upper(), size, color, 700, .075 * size)


def art(path, title, w, h, body, *, status='modelo', mm=None, output='png', use=None, backgrounds='Fundo incorporado', notes=''):
    src = path + '.svg'
    body = re.sub(r'<g id="(?:simbolo|nome-sos|nome-imoveis|descritor|fundo)"', '<g', body)
    write(src, svg(w, h, fonts() + body, title, units='mm' if mm else '', px=mm))
    record = {'fonte': src, 'titulo': title, 'largura': w, 'altura': h, 'status': status, 'uso': use or title,
              'fundos': backgrounds, 'observacoes': notes}
    if mm:
        record['mm'] = mm
    if output:
        record['arquivo'] = path + '.' + output
    JOBS.append(record)
    return record


def property_feed(path, purpose, color):
    w, h = 1080, 1350
    body = (rect(0, 0, w, h, CAL) + lock(68, 62, 232) + label(1012, 92, 'IMOBILIÁRIA', CINZA, 21).replace('text-anchor="start"', 'text-anchor="end"') +
            text(68, 226, purpose, 104, color, 700, -4) + picture('imovel', 68, 261, 944, 580) +
            rect(70, 790, 288, 49, GRAFITE) + label(87, 822, 'FOTO ILUSTRATIVA', BRANCO, 17) +
            text(68, 922, '[Tipo de imóvel]', 58, GRAFITE, 700, -1.8) + text(68, 980, '[Bairro] · [Município/UF]', 30, CINZA, 500) +
            text(1012, 926, '[Preço]', 50, color, 700, -1.5, 'end') + text(1012, 978, '[Condição/período]', 26, CINZA, 500, 0, 'end') +
            line(68, 1016, 1012, 1016) + ''.join(icon_at(i, x, 1048, 30, TELHA) + text(x + 41, 1071, s, 27)
            for i, x, s in [('area', 68, '[Área] m²'), ('quartos', 313, '[ ] quartos'), ('banheiros', 568, '[ ] banheiros'), ('vagas', 835, '[ ] vagas')]) +
            text(68, 1173, 'Solicite informações', 36, GRAFITE, 700) + text(1012, 1173, 'Ref. [Código]', 25, CINZA, 600, 0, 'end') +
            line(68, 1205, 1012, 1205) + text(68, 1254, '[Contato] · [Identificação profissional aplicável]', 26, GRAFITE, 500) +
            label(68, 1302, 'MODELO DEMONSTRATIVO', CINZA, 17))
    return art(path, purpose + ' | Modelo de anúncio', w, h, body, status='modelo demonstrativo',
               use='Feed e divulgação imobiliária', notes='Trocar foto e preencher preço, metragem, condições, código, contato e identificação aplicável.')


def photo_blank(x, y, w, h, title):
    start = rect(x, y, w, h, AREIA)
    lines = [
        line(x + 36, y + 90, x + 36, y + 36, CINZA, 2), line(x + 36, y + 36, x + 90, y + 36, CINZA, 2),
        line(x + w - 36, y + h - 90, x + w - 36, y + h - 36, CINZA, 2), line(x + w - 36, y + h - 36, x + w - 90, y + h - 36, CINZA, 2),
    ]
    return start + ''.join(lines) + text(x + w / 2, y + h / 2 + 6, title, 30, CINZA, 500, anchor='middle')


def carrossel():
    base = '07-imobiliaria/carrossel/'
    w, h = 1080, 1350
    common = rect(0, 0, w, h, CAL) + lock(68, 68, 232) + label(68, 1290, 'MODELO DEMONSTRATIVO', CINZA, 17)
    for idx, (title, block) in enumerate([
        ('Conheça o imóvel', picture('imovel', 68, 320, 944, 714) + rect(68, 984, 282, 50, GRAFITE) + label(86, 1016, 'FOTO ILUSTRATIVA', BRANCO, 17) +
         text(68, 1125, '[Tipo] · [Bairro] · [Negociação]', 35, GRAFITE, 700) + text(68, 1190, 'Ref. [Código]  ·  Deslize para ver os ambientes', 26, CINZA, 500)),
        ('Veja os ambientes', photo_blank(68, 320, 944, 714, '[Insira uma foto autorizada do ambiente]') +
         text(68, 1125, '[Nome do ambiente]', 35, GRAFITE, 700) + text(68, 1190, '[Característica observável ou medida conferida]', 26, CINZA, 500)),
        ('Solicite informações', rect(68, 328, 944, 698, GRAFITE) +
         wordlines(114, 470, ['[Tipo de imóvel]', '[Bairro] · [Município/UF]'], 42, 80, BRANCO) +
         wordlines(114, 684, ['[Preço e unidade]', '[Área] m² · [Quartos] · [Banheiros] · [Vagas]'], 33, 70, CAL, 500) +
         text(114, 932, '[Característica principal confirmada]', 31, CAL, 500) +
         text(68, 1130, '[Contato] · Ref. [Código]', 36) + text(68, 1188, '[Identificação profissional aplicável]', 26, CINZA, 500)),
    ], 1):
        art(base + f'{idx:02d}-' + ['abertura', 'ambiente', 'detalhes-e-contato'][idx - 1],
            f'Carrossel | {title}', w, h, common + label(1012, 98, f'{idx} / 3', CINZA, 21).replace('text-anchor="start"', 'text-anchor="end"') +
            text(68, 240, title, 82, TELHA, 700, -3) + block, status='modelo demonstrativo',
            use='Carrossel imobiliário de 3 peças', notes='Pode duplicar o quadro de ambientes. Confirmar ordem, legenda, direitos e identificação.')


def stories(path, category, headline, img, cta, mode='story'):
    w, h = 1080, 1920
    palette = GRAFITE if category == 'Manutenção' else TELHA
    story = (rect(0, 0, w, h, palette) + picture(img, 0, 1258, w, 662) +
             lock(88, 295, 269, 'horizontal', 'negativa') + label(88, 453, category, BRANCO, 23) +
             wordlines(88, 585, headline, 98, 103, BRANCO) +
             line(88, 832, 992, 832, CAL, 2) + text(88, 901, cta, 37, BRANCO, 600) +
             text(88, 956, '[Contato] · [Referência, se aplicável]', 27, CAL, 500) +
             label(88, 1097, 'MODELO DEMONSTRATIVO · FOTO ILUSTRATIVA', CAL, 17))
    use = {'story': 'Story orgânico e Status', 'capa': 'Capa de vídeo vertical', 'status': 'WhatsApp Status'}[mode]
    if mode == 'capa':
        story = (rect(0, 0, w, h, GRAFITE) + picture(img, 0, 1175, w, 745) +
                 vector(mark(749, 133, 285, '#35302E'), named=False) +
                 lock(88, 517, 236, 'horizontal', 'negativa') + label(88, 658, category, CAL, 22) +
                 wordlines(88, 780, headline, 90, 102, BRANCO) + label(88, 1070, 'CAPA DEMONSTRATIVA · FOTO ILUSTRATIVA', CAL, 17))
    return art(path, use + ' | ' + category, w, h, story, status='modelo demonstrativo', use=use,
               notes='9:16. Conferir recortes da conta, controles no vídeo e prévia em celular antes do envio.')


def service_post(path, category, title, pic, short):
    w, h = 1080, 1350
    exp = (rect(0, 0, w, h, CAL) + lock(68, 63, 242) + label(68, 224, category, TELHA) +
           wordlines(68, 342, title, 94, 98) + picture(pic, 68, 495, 944, 542) +
           rect(68, 988, 301, 49, GRAFITE) + label(87, 1020, 'FOTO ILUSTRATIVA', BRANCO, 18) +
           text(68, 1106, short, 34, GRAFITE, 500) + text(68, 1173, 'Solicite um orçamento', 40, TELHA, 700) +
           line(68, 1210, 1012, 1210) + label(68, 1279, 'MODELO DEMONSTRATIVO', CINZA, 17))
    return art(path, category + ' | Publicação', w, h, exp, status='modelo demonstrativo',
               notes='Substituir a imagem em peças de serviço realizado e conferir o escopo.')


def social():
    property_feed('07-imobiliaria/venda/imovel-a-venda-feed', 'À venda', TELHA)
    property_feed('07-imobiliaria/locacao/imovel-para-alugar-feed', 'Para alugar', GRAFITE)
    carrossel()
    stories('07-imobiliaria/stories/imovel-story', 'Imobiliária', ['Conheça', 'este imóvel'], 'imovel', 'Solicite informações')
    stories('07-imobiliaria/stories/imovel-capa-video', 'Imobiliária', ['Visita ao', 'imóvel'], 'imovel', '', 'capa')
    for folder in ['whatsapp', 'instagram', 'facebook']:
        (ROOT / f'11-redes-sociais/{folder}').mkdir(parents=True, exist_ok=True)
        sizes = (512,) if folder == 'whatsapp' else (1024,)
        for size in sizes:
            write(f'11-redes-sociais/{folder}/foto-de-perfil-{size}.png', (ROOT / f'19-exportacoes/png/sos-avatar-{size}.png').read_bytes())
    stories('11-redes-sociais/whatsapp/status-imobiliaria', 'Imobiliária', ['Imóveis à venda', 'e para alugar'], 'imovel', 'Solicite informações', 'status')
    stories('11-redes-sociais/whatsapp/status-reformas', 'Reformas', ['Pintura e', 'acabamentos'], 'reforma', 'Solicite um orçamento', 'status')
    stories('11-redes-sociais/whatsapp/status-manutencao', 'Manutenção', ['Manutenção', 'do imóvel'], 'manutencao', 'Conte o que precisa de reparo', 'status')
    stories('11-redes-sociais/instagram/reformas-story', 'Reformas', ['Reformas e', 'adequações'], 'reforma', 'Solicite um orçamento')
    stories('11-redes-sociais/instagram/manutencao-story', 'Manutenção', ['Cuidados com', 'seu imóvel'], 'manutencao', 'Descreva o serviço no atendimento')
    stories('11-redes-sociais/instagram/servicos-capa-video', 'Reformas', ['Etapas da', 'reforma'], 'reforma', '', 'capa')
    service_post('11-redes-sociais/instagram/post-reformas', 'Reformas', ['Pintura e', 'acabamentos'], 'reforma', 'Descreva quais ambientes precisam de reforma.')
    service_post('11-redes-sociais/instagram/post-manutencao', 'Manutenção', ['Manutenção', 'para imóveis'], 'manutencao', 'Conte o que precisa ser reparado.')
    logo_intro = (rect(0, 0, 1080, 1350, TELHA) + lock(86, 82, 246, 'horizontal', 'negativa') +
                  f'<g transform="translate(548 416)">{vector(mark(w=448, color="#B64352"))}</g>' +
                  wordlines(86, 518, ['A nova marca', 'da SOS Imóveis'], 104, 112, BRANCO) +
                  line(86, 814, 994, 814, '#D4A5AA') + wordlines(86, 898, ['Venda e aluguel de imóveis', 'Reformas', 'Manutenção'], 46, 79, BRANCO, 600) +
                  label(86, 1256, 'MODELO PARA APROVAÇÃO', CAL, 17))
    art('11-redes-sociais/instagram/post-apresentacao-identidade', 'Apresentação da marca', 1080, 1350, logo_intro,
        use='Publicação de lançamento após aprovação', notes='Remover a indicação de modelo quando a marca e a peça forem aprovadas.')
    highlights = [('venda', 'imobiliaria'), ('aluguel', 'imobiliaria'), ('reformas', 'reformas'), ('manutencao', 'manutencao'), ('contato', 'contato')]
    for key, kind in highlights:
        body = rect(0, 0, 1080, 1920, TELHA) + f'<circle cx="540" cy="960" r="275" fill="{CAL}"/>' + icon_at(kind, 429, 824, 222, TELHA)
        body += text(540, 1113, {'manutencao': 'Manutenção'}.get(key, key.title()), 48, GRAFITE, 700, anchor='middle')
        art(f'11-redes-sociais/instagram/destaques/{key}', 'Destaque | ' + key, 1080, 1920, body,
            use='Capa de Destaque', notes='Centralizar a seleção sobre o ícone e conferir o corte circular no aplicativo.')
    facebook = (rect(0, 0, 851, 315, TELHA) + vector(mark(15, 18, 290, '#B94352')) +
                lock(312, 89, 286, 'horizontal', 'negativa') + text(313, 181, 'Venda e aluguel de imóveis', 25, BRANCO, 700) +
                text(313, 219, 'Reformas e manutenção', 23, CAL, 500))
    art('11-redes-sociais/facebook/capa-pagina-851x315', 'Capa de Página Facebook', 851, 315, facebook, output='jpg',
        notes='Arte para Página, com conteúdo à direita do avatar. Testar recorte na conta e no dispositivo antes de salvar.')
    share = (rect(0, 0, 1200, 630, CAL) + picture('imovel', 638, 0, 562, 630) +
             lock(64, 83, 353) + wordlines(64, 292, ['Venda e aluguel', 'de imóveis'], 57, 61) +
             text(64, 454, 'Reformas e manutenção', 35, TELHA, 600) + label(64, 547, 'FOTO ILUSTRATIVA', CINZA, 16))
    art('16-site-e-sistema/social/compartilhamento-1200x630', 'Imagem de compartilhamento', 1200, 630, share, output='jpg',
        notes='Open Graph. Usar URL HTTPS pública no futuro e trocar a foto ilustrativa por uma foto autorizada se houver.')


def plate(path, rental=False):
    w, h = 1200, 800
    bg = GRAFITE if rental else TELHA
    title = 'ALUGA-SE' if rental else 'VENDE-SE'
    body = (rect(0, 0, w, h, bg) + lock(79, 66, 335, 'horizontal', 'negativa') +
            label(1120, 113, 'IMOBILIÁRIA', CAL, 26).replace('text-anchor="start"', 'text-anchor="end"') +
            text(78, 354, title, 195, BRANCO, 700, -7) + line(80, 413, 1120, 413, CAL, 2) +
            text(80, 534, '[Contato autorizado]', 64, BRANCO, 700) +
            text(80, 621, 'Ref. [Código] · [Identificação profissional aplicável]', 32, CAL, 600) +
            label(80, 732, 'MODELO DEMONSTRATIVO', CAL, 19))
    art(path, 'Placa | ' + title.title(), w, h, body, status='arte-base', mm=(600, 400), output='pdf',
        notes='Escala nominal 1:1. Inserir contato e identificação aplicável. Confirmar substrato, fixação, sangria e distância de leitura.')


def physical():
    plate('07-imobiliaria/placas/placa-vende-se-600x400mm')
    plate('07-imobiliaria/placas/placa-aluga-se-600x400mm', True)
    physical_marks = [
        ('12-uniformes/camiseta-frente-negativa', 'Camiseta | peito esquerdo', 'horizontal', 'negativa', 85, 'Tecido escuro. Serigrafia clara.'),
        ('12-uniformes/polo-peito-mono', 'Polo | peito esquerdo', 'simbolo', 'mono', 34, 'Tecido claro. Bordado de uma cor.'),
        ('12-uniformes/uniforme-tecnico-costas', 'Uniforme de trabalho | costas', 'horizontal', 'negativa', 240, 'Tecido escuro. A frente identifica a pessoa, quando aplicável.'),
        ('12-uniformes/bone-bordado-mono', 'Boné | bordado frontal', 'simbolo', 'mono', 42, 'Tecido claro. Conferir curvatura e gabarito.'),
        ('13-veiculos/letreiro-porta-base', 'Veículo | assinatura para porta', 'horizontal', 'positiva', 500, 'Largura inicial. Medir painéis, vincos e folgas no veículo.'),
        ('14-fachada-e-sinalizacao/assinatura-fachada-base', 'Fachada | assinatura para letreiro', 'horizontal', 'negativa', 1400, 'Largura de referência. Confirmar área, leitura e fixação.'),
        ('15-brindes/caneta-uma-tinta', 'Caneta | arte de uma tinta', 'horizontal', 'mono', 38, 'Largura inicial. Ajustar gravação à área do corpo da caneta.'),
    ]
    for path, title, typ, mode, width, note in physical_marks:
        (w, h), paths = shapes(typ, mode)
        art(path, title, w, h, vector(paths), mm=(width, round(width * h / w, 2)), output='pdf',
            status='arte-base', backgrounds='Transparente, fundo ' + ('escuro' if mode == 'negativa' else 'claro'),
            notes=note + ' Confirmar prova antes de produzir.')
    badge = (rect(0, 0, 540, 860, CAL) + rect(0, 0, 540, 74, TELHA) + lock(45, 113, 245) +
             rect(45, 219, 245, 289, AREIA) + text(167, 375, '[Foto]', 26, CINZA, 600, anchor='middle') +
             text(45, 596, '[Nome]', 55, GRAFITE, 700) + text(45, 660, '[Função]', 33, GRAFITE, 500) +
             line(45, 721, 495, 721) + label(45, 780, 'IDENTIFICAÇÃO INTERNA', CINZA, 19))
    art('12-uniformes/cracha-54x86mm', 'Crachá | frente', 540, 860, badge, mm=(54, 86), status='arte-base', output='pdf',
        notes='Preencher nome, função e foto autorizados. Alinhar furo ou suporte com fornecedor.')
    inst = (rect(0, 0, 1200, 800, GRAFITE) + lock(90, 91, 554, 'principal', 'negativa') +
            line(90, 350, 1110, 350, '#706563') +
            wordlines(90, 451, ['Imobiliária', 'Reformas e manutenção'], 66, 84, CAL, 600) +
            text(90, 706, '[Contato autorizado]', 41, CAL, 500))
    art('14-fachada-e-sinalizacao/placa-institucional-600x400mm', 'Placa institucional', 1200, 800, inst, mm=(600, 400), status='arte-base', output='pdf',
        notes='Assinatura e atendimento em blocos separados. Confirmar instalação e contato.')
    guide = (rect(0, 0, 900, 300, CAL) + lock(44, 32, 188) + text(44, 215, '[Destino]', 112, GRAFITE, 700) +
             icon_at('seta', 700, 95, 130, TELHA))
    art('14-fachada-e-sinalizacao/placa-direcional-300x100mm', 'Sinalização direcional', 900, 300, guide, mm=(300, 100), status='arte-base', output='pdf',
        notes='Editar destino e orientar a seta conforme o local. Confirmar requisitos do ambiente.')
    papers()


def papers():
    card_f = (rect(0, 0, 900, 500, TELHA) + lock(68, 118, 460, 'principal', 'negativa') +
              text(68, 385, 'Imobiliária · Reformas · Manutenção', 35, CAL, 500))
    card_b = (rect(0, 0, 900, 500, CAL) + lock(58, 50, 247) + text(58, 221, '[Nome da pessoa]', 62, GRAFITE, 700) +
              text(58, 274, '[Função]', 37, TELHA, 600) + line(58, 318, 842, 318) +
              text(58, 377, '[Telefone] · [E-mail]', 31, GRAFITE, 500) +
              text(58, 437, '[Identificação profissional aplicável]', 28, CINZA, 500))
    for side, body in (('frente', card_f), ('verso', card_b)):
        art(f'09-papelaria/cartao-90x50mm-{side}', 'Cartão | ' + side, 900, 500, body, mm=(90, 50), status='arte-base', output='pdf',
            notes='Formato de corte. Ajustar sangria e papel à gráfica. Inserir dados autorizados no verso.')
    envelope = (rect(0, 0, 1100, 550, BRANCO) + lock(60, 58, 280) +
                text(60, 164, '[Remetente e endereço]', 25, CINZA, 500) + rect(560, 262, 470, 185, CAL) +
                text(586, 324, '[Destinatário]', 34, GRAFITE) + text(586, 382, '[Endereço e CEP]', 25, CINZA, 500))
    art('09-papelaria/envelope-dl-220x110mm', 'Envelope DL | frente', 1100, 550, envelope, mm=(220, 110), status='arte-base', output='pdf',
        notes='Arte para envelope pronto. Confirmar área imprimível e posição de janela, quando houver.')
    folder = (rect(0, 0, 880, 1240, CAL) + lock(74, 80, 455, 'com-descritor') +
              f'<g transform="translate(280 630)">{vector(mark(w=560, color=AREIA))}</g>' + label(74, 1148, 'SOS IMÓVEIS', CINZA, 21))
    art('09-papelaria/pasta-capa-220x310mm', 'Pasta A4 | face externa', 880, 1240, folder, mm=(220, 310),
        status='arte-base', output='pdf', notes='Aplicar na faca aprovada pelo fornecedor, com o bolso e a lombada definidos à parte.')
    sig = '''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Assinatura de e-mail SOS Imóveis</title>
<body style="margin:24px;background:#fff;color:#211f1e">
<table role="presentation" cellpadding="0" cellspacing="0" style="border-collapse:collapse;font-family:Arial,sans-serif;font-size:13px;line-height:1.55;color:#211f1e">
<tr><td style="padding:0 16px;border-left:4px solid #a42537">
<strong style="font-size:17px">[Seu nome]</strong><br><span>[Sua função]</span><br>
<strong style="color:#a42537;font-size:15px">SOS Imóveis</strong><br>Imobiliária · Reformas · Manutenção<br>
[Telefone autorizado] &nbsp;|&nbsp; [E-mail autorizado]
</td></tr></table></body></html>'''
    write('09-papelaria/assinatura-email.html', sig)


def furniture(w, h, kind):
    top = f'<rect width="{w}" height="{h}" fill="{AREIA}"/>'
    if kind == 'vehicle':
        return top + f'<path d="M115 294h82l65-102h260l79 99h239l32 46v76H110v-94Z" fill="{BRANCO}" stroke="#958981" stroke-width="3"/><path d="M270 208h119v82H222Zm134 0h105l59 82H404Z" fill="#A69E95"/><path d="M391 207v202m176-116v117m-372-116v116" stroke="#C7BBB0" stroke-width="2"/><circle cx="237" cy="410" r="53" fill="{GRAFITE}"/><circle cx="738" cy="410" r="53" fill="{GRAFITE}"/><circle cx="237" cy="410" r="29" fill="#9C928A"/><circle cx="738" cy="410" r="29" fill="#9C928A"/>'
    if kind in ('shirt', 'polo', 'work'):
        total = ('M224 130 341 102Q460 183 579 102L696 130 814 250 715 340 639 276 651 526H269l12-250-76 64-100-90Z')
        color = BRANCO if kind == 'polo' else GRAFITE
        neckline = f'<path d="m341 102 62 84 57-38 57 38 62-84" fill="none" stroke="#A59A92" stroke-width="4"/>' if kind == 'polo' else '<path d="M339 103Q455 213 581 103" stroke="#554D49" fill="none" stroke-width="5"/>'
        return top + f'<path d="M220 530H700" stroke="#D9CABA" stroke-width="12"/><path d="{total}" fill="{color}" stroke="#81756D" stroke-width="2"/>' + neckline
    if kind == 'cap':
        return top + f'<ellipse cx="475" cy="464" rx="260" ry="35" fill="#D5C5B6"/><path d="M275 371V276c0-117 90-160 185-160s185 43 185 160v95Z" fill="{CAL}" stroke="#A79B8E" stroke-width="3"/><path d="M276 373c54-62 314-62 370 0 0 64-92 90-184 90s-186-26-186-90Z" fill="{BRANCO}" stroke="#C9BAAB" stroke-width="3"/>'
    if kind == 'pen':
        return top + f'<path d="M175 305 248 270H699q37 0 37 37t-37 37H248Z" fill="{CAL}" stroke="#A79B8E" stroke-width="3"/><path d="M590 270h100v74H590z" fill="{TELHA}"/><path d="M175 305 227 281v49Z" fill="{GRAFITE}"/>'
    return top


def mockup(path, name, kind, op):
    w, h = 920, 580
    body = furniture(w, h, kind) + op + rect(0, 0, 920, 61, CAL) + label(26, 37, name, GRAFITE, 15)
    art('17-mockups-e-previas/' + path, name, w, h, body, status='simulação',
        use='Prova visual de posicionamento', notes='Elevação ilustrativa. Usar a arte-base correspondente para finalizar a produção.')


def mockups():
    mockup('camiseta-frente', 'Camiseta · Frente', 'shirt', lock(501, 223, 99, 'horizontal', 'negativa'))
    mockup('polo-frente', 'Polo · Frente', 'polo', lock(527, 231, 47, 'simbolo'))
    mockup('uniforme-costas', 'Uniforme técnico · Costas', 'work',
           lock(310, 222, 303, 'horizontal', 'negativa') + text(461, 320, 'Reformas e manutenção', 23, BRANCO, 600, anchor='middle'))
    mockup('bone-frente', 'Boné · Frente', 'cap', lock(426, 220, 70, 'simbolo', 'mono'))
    mockup('caneta-perfil', 'Caneta · Área de gravação', 'pen', lock(342, 295, 167, 'horizontal', 'mono'))
    mockup('veiculo-lateral', 'Veículo · Lateral ilustrativa', 'vehicle',
           lock(400, 311, 158) + text(404, 369, 'Reformas e manutenção', 13, GRAFITE) +
           text(607, 355, '[Contato autorizado]', 16, TELHA) + rect(595, 378, 236, 12, TELHA))
    facade = rect(105, 153, 707, 354, '#B9A99B') + rect(105, 169, 707, 171, GRAFITE) + lock(167, 208, 366, 'horizontal', 'negativa')
    facade += text(167, 307, 'Imobiliária · Reformas · Manutenção', 21, CAL, 500)
    facade += rect(181, 340, 145, 167, '#716C67') + rect(385, 356, 343, 128, '#8F8980') + line(506, 356, 506, 483, '#BCB1A7', 4)
    mockup('fachada-elevacao', 'Fachada · Elevação ilustrativa', '', facade)
    sale_study = (picture('imovel', 0, 61, 920, 519) + rect(239, 386, 19, 194, GRAFITE) + rect(618, 388, 19, 192, GRAFITE) +
                  rect(194, 215, 492, 269, TELHA) + lock(221, 243, 159, 'horizontal', 'negativa') +
                  text(220, 361, 'VENDE-SE', 81, BRANCO, 700, -3) + text(220, 425, '[Contato autorizado]', 29, BRANCO))
    mockup('placa-venda-contexto', 'Placa imobiliária · Simulação em imóvel fictício', '', sale_study)


def web_assets():
    base = '16-site-e-sistema'
    for name in ('horizontal-positiva', 'horizontal-negativa', 'principal-positiva', 'principal-negativa', 'simbolo-telha', 'simbolo-negativa', 'favicon'):
        write(f'{base}/logos/sos-{name}.svg', (ROOT / f'19-exportacoes/svg/sos-{name}.svg').read_bytes())
    for name in ('sos-favicon-32.png', 'sos-favicon-180.png', 'sos-favicon-192.png', 'sos-favicon-512.png'):
        write(f'{base}/icones/{name}', (ROOT / f'19-exportacoes/png/{name}').read_bytes())
    write(f'{base}/icones/favicon.ico', (ROOT / '19-exportacoes/outros-formatos/sos-favicon.ico').read_bytes())
    for path in (ROOT / '06-elementos-graficos/icones').glob('*.svg'):
        write(f'{base}/icones/{path.name}', path.read_bytes())
    for path in (TYPE / 'web').iterdir():
        write(f'{base}/fontes/{path.name}', path.read_bytes())
    write(f'{base}/fontes/OFL-InstrumentSans.txt', (TYPE / 'OFL-InstrumentSans.txt').read_bytes())
    write(f'{base}/design-tokens.css', '''@import url("./fontes/fontes.css");
:root {
  --sos-telha: #A42537; --sos-grafite: #211F1E; --sos-cal: #F6F1E9;
  --sos-areia: #E6DBCE; --sos-cinza: #57504A; --sos-branco: #FFFFFF;
  --sos-font: "Instrument Sans", Arial, sans-serif;
  --sos-grade: 8px; --sos-margem: 24px; --sos-conteudo: 1200px;
}
@media (min-width: 960px) { :root { --sos-margem: 64px; } }
''')


if __name__ == '__main__':
    social()
    physical()
    mockups()
    web_assets()
    write('scripts/artes.json', json.dumps(JOBS, ensure_ascii=False, indent=2) + '\n')
    print(f'{len(JOBS)} artes editáveis geradas.')


"""Fonte HTML do manual, prancha-resumo e catálogo visual."""

import json

from artes import line, lock, rect, text
from kit_digital import figure, picture, queue, ref, HTML_JOBS
from marca import DATE, MINS, P, ROOT, SPECS, inline_logo, mark, svg, tokens, vector, write

MANUAL = '18-manual/arquivo-fonte/manual-identidade-sos-v1.html'
BOARD = '18-manual/arquivo-fonte/prancha-resumo-sos.html'
CAT = 'catalogo-visual.html'
PAGES = []
BASE = '''
@page{size:A4 landscape;margin:0}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#ded6cc;color:#211f1e;font-family:"Instrument Sans",Arial,sans-serif}
img,svg{display:block;max-width:100%}p,h1,h2,h3,figure{margin:0}
a{color:inherit}a:focus-visible{outline:3px solid #a42537;outline-offset:5px}
.print-page{width:297mm;height:210mm;margin:20px auto;background:#f6f1e9;padding:44px 56px 55px;position:relative;overflow:hidden}
.page-head{display:flex;justify-content:space-between;align-items:center;padding-bottom:14px;border-bottom:1px solid #cbbfb4;font-size:12px;font-weight:650;text-transform:uppercase;letter-spacing:.09em}
.page-head span:last-child{color:#a42537}.page-body{margin-top:28px}
.page-footer{position:absolute;bottom:23px;left:56px;right:56px;padding-top:12px;border-top:1px solid #cbbfb4;display:flex;justify-content:space-between;font-size:12px;color:#57504a}
h1,h2,h3{line-height:1;letter-spacing:-.045em} h1{font-size:96px} h2{font-size:54px;font-weight:700} h3{font-size:24px;font-weight:700}
p{line-height:1.45} .lede{font-size:19px;line-height:1.4;max-width:74ch;margin:13px 0 24px}.tight{margin-bottom:15px}.brand-mark svg{width:100%;height:auto}
.note{color:#57504a;font-size:14px;margin-top:13px;line-height:1.45}
.kicker{font-size:12px;text-transform:uppercase;font-weight:700;letter-spacing:.12em;color:#a42537}
.white,.canvas{background:white}.dark{background:#211f1e;color:#fff}.red{background:#a42537;color:#fff}.sand{background:#e6dbce}
.dark .page-head,.red .page-head,.dark .page-footer,.red .page-footer{border-color:#89716d}
.dark .page-head span,.dark .page-footer,.red .page-head span,.red .page-footer,.red .note,.dark .note,.red .kicker,.dark .kicker{color:#f6f1e9}
.split{display:grid;grid-template-columns:1fr 1fr;gap:20px}.split.wide-left{grid-template-columns:1.5fr 1fr}.split.wide-right{grid-template-columns:1fr 1.5fr}
.stack{display:grid;gap:14px}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.grid.four{grid-template-columns:repeat(4,1fr)}.grid+.split{margin-top:12px}
.panel{background:#fff;padding:22px}.panel.sand{background:#e6dbce}.panel.red{background:#a42537}.panel.dark{background:#211f1e}
.panel h3{margin-bottom:10px}.panel p{font-size:15px;line-height:1.4}.panel p+p{margin-top:10px}
.block{display:flex;align-items:center;justify-content:center;min-height:120px;padding:20px}.block svg{height:auto}.block img{object-fit:contain;max-height:219px}
.entry{border-top:1px solid #cbbfb4;padding:13px 0 0}.entry h3{font-size:20px;margin-bottom:7px}.entry p{font-size:15px}
.photo{width:100%;object-fit:cover;object-position:57% 50%}.image-note{color:#57504a;font-size:12px;margin-top:6px}
caption{text-align:left} table{width:100%;border-collapse:collapse;font-size:15px}th,td{padding:8px 9px;border-bottom:1px solid #d6c8bd;text-align:left} th{font-size:12px;text-transform:uppercase;letter-spacing:.07em;color:#a42537}
.section-label{font-size:14px;color:#57504a;font-weight:650;margin-top:8px}
.folio-grid{display:grid;grid-template-columns:1fr 1fr;gap:11px 35px;margin-top:33px}
.folio-grid a{display:grid;grid-template-columns:68px auto;gap:14px;align-items:baseline;border-top:1px solid #cbbfb4;padding:16px 0 5px;text-decoration:none;font-weight:700;font-size:20px}
.folio-grid a span{color:#a42537;font-size:13px;letter-spacing:.12em}
.cover{padding:0;background:#a42537;color:#fff;display:grid;grid-template-columns:1fr 1fr}
.cover .page-body{margin:0;padding:62px 50px 55px 56px}.cover h1{margin:122px 0 24px;line-height:.88;font-size:110px;letter-spacing:-.068em}
.cover .lede{font-size:22px;max-width:25ch}.cover .cover-media{height:100%;position:relative}.cover .cover-media img{height:100%;width:100%;object-fit:cover;object-position:54% center}
.cover .version{margin-top:105px;font-size:13px;color:#f6f1e9;display:flex;gap:12px;align-items:center}.cover .version:before{content:"";width:30px;border-top:1px solid #e6dbce}
.cover figcaption{position:absolute;bottom:25px;right:22px;background:#211f1e;color:white;padding:8px 12px;font-size:12px}
.mini{min-height:62px}.mini-copy{padding:15px}.mini-copy h3{font-size:19px}.mini-copy p{font-size:13px}
.sample-matrix{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.sample-matrix>.panel{padding:14px}.sample-matrix .block{min-height:92px;padding:10px}
.gallery{display:flex;gap:16px;align-items:flex-start}.gallery figure{flex:1;min-width:0;background:#fff;padding:12px}.gallery img{width:100%;max-height:363px;object-fit:contain}
.gallery figcaption{margin-top:8px;font-size:13px;font-weight:650}.gallery .dark-media{background:#211f1e}
.swatches{display:grid;grid-template-columns:repeat(5,1fr);gap:10px}.swatch{padding:14px;height:102px;display:flex;flex-direction:column;justify-content:flex-end}
.swatch strong{font-size:20px}.swatch span{font-size:13px}.key{color:#a42537;font-weight:700}.specimen{font-size:77px;line-height:.96;letter-spacing:-.055em;font-weight:700;margin:9px 0 24px}
.pill{display:inline-block;border:1px solid #a42537;color:#a42537;padding:5px 8px;font-size:12px;font-weight:700;margin:0 0 10px}
.dark .pill,.red .pill{color:#fff;border-color:#fff}
.cards-short{grid-template-columns:repeat(3,1fr);gap:12px}.cards-short .panel{padding:16px}
.card-photo{height:185px}.ratio img{width:100%}
.linklist{display:grid;gap:7px;font-size:13px}.linklist a{text-underline-offset:4px}
@media print{body{background:white}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}.print-page{margin:0;break-after:page}.print-page:last-of-type{break-after:auto}}
'''
COLOR_NAMES = {'telha': 'Telha', 'grafite': 'Grafite', 'cal': 'Cal', 'areia': 'Areia', 'cinza': 'Cinza'}
SECTION = {2: 'Índice', 3: 'A empresa', 5: 'Reformulação', 8: 'Desenho', 15: 'Sistema visual',
           22: 'Aplicações', 29: 'Comunicação', 30: 'Produção'}


def photo(kind, alt, css='photo'):
    return picture(MANUAL, kind, alt, css)


def media(rel, alt='', css=''):
    return figure(MANUAL, rel, alt, css)


def brand(layout='principal', mode='positiva', width=280):
    return f'<div class="brand-mark" style="width:{width}px;max-width:100%">{inline_logo(layout, mode)}</div>'


def panel(html, css=''):
    return f'<div class="panel {css}">{html}</div>'


def split(l, r, kind=''):
    return f'<div class="split {kind}">{l}{r}</div>'


def grid(items, style=''):
    return f'<div class="grid {style}">' + ''.join(items) + '</div>'


def entry(title, body):
    return f'<div class="entry"><h3>{title}</h3><p>{body}</p></div>'


def body(title, paragraph, detail=''):
    return f'<h3>{title}</h3><p>{paragraph}</p>' + (f'<p>{detail}</p>' if detail else '')


def lede(copy):
    return f'<p class="lede">{copy}</p>'


def note(copy):
    return f'<p class="note">{copy}</p>'


def frame(title, src, alt=''):
    return f'<figure>{media(src, alt or title)}<figcaption>{title}</figcaption></figure>'


def block(content, bg='', height=132):
    return f'<div class="block {bg}" style="min-height:{height}px">{content}</div>'


def tbl(headers, rows):
    return '<table><thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in headers) + '</tr></thead><tbody>' + ''.join(
        '<tr>' + ''.join(f'<td>{v}</td>' for v in row) + '</tr>' for row in rows) + '</tbody></table>'


def page(title, content, css=''):
    n = len(PAGES) + 1
    section = next(value for i, value in reversed(SECTION.items()) if n >= i)
    PAGES.append(f'<section id="p{n:02d}" class="print-page {css}"><header class="page-head"><span>SOS Imóveis / Identidade visual</span><span>{section}</span></header><div class="page-body"><h2>{title}</h2>{content}</div><footer class="page-footer"><span>Proposta 1.0 · {DATE}</span><span>{n:02d} / 30</span></footer></section>')


def diagram_construction():
    motif = vector(mark(50, 35, 252))
    s = rect(0, 0, 375, 333, '#EEE7DE')
    for x in range(32, 339, 18):
        s += line(x, 11, x, 304, '#DBCEC0', 0.7)
    for y in range(17, 305, 18):
        s += line(20, y, 342, y, '#DBCEC0', 0.7)
    s += motif + line(50, 297, 302, 297, '#57504A', 1)
    s += line(50, 292, 50, 302, '#57504A', 1) + line(302, 292, 302, 302, '#57504A', 1)
    s += text(175, 320, '84 unidades', 13, P['cinza'], anchor='middle')
    s += line(322, 35, 322, 281, '#57504A', 1) + line(318, 35, 326, 35, '#57504A', 1) + line(318, 281, 326, 281, '#57504A', 1)
    s += text(338, 163, '82 u', 12, P['cinza'])
    return svg(375, 333, s, 'Construção do pórtico com as dimensões reais do mestre')


def diagram_clear():
    s = rect(0, 0, 314, 162, '#E6DBCE')
    s += rect(20, 20, 274, 122, '#F6F1E9', 'stroke="#A42537" stroke-dasharray="5 5"')
    s += rect(40, 40, 234, 82, '#FFFFFF', 'stroke="#D0C0B3"')
    s += lock(40, 40, 234, 'principal')
    for x, y in ((20, 20), (274, 20), (20, 122), (274, 122)):
        s += rect(x, y, 20, 20, '#D99CA2') + text(x + 10, y + 14, 'x', 12, P['grafite'], anchor='middle')
    return svg(314, 162, s, 'Área mínima de proteção de 20 unidades em volta da assinatura')


def manual():
    PAGES.append(f'''<section id="p01" class="print-page cover"><div class="page-body">{brand("horizontal", "negativa", 269)}
<h1>Identidade<br>visual</h1><p class="lede">Imobiliária<br>Reformas e manutenção</p>
<p class="version">Proposta 1.0 · {DATE} · Barcarena / PA</p></div><figure class="cover-media">{photo("imovel", "Casa fictícia usada como imagem editorial")}<figcaption>Fotografia ilustrativa</figcaption></figure></section>''')
    toc = [(3, 'A empresa e suas frentes'), (5, 'Reformulação e alternativas'), (8, 'Conceito e desenho'),
           (10, 'Assinaturas e versões'), (12, 'Proteção, proporção e redução'), (15, 'Cores e tipografia'),
           (17, 'Composição e fotografia'), (22, 'Aplicações e documentos'), (28, 'Site e sistema'),
           (29, 'Identidade verbal'), (30, 'Produção e arquivos')]
    page('Sumário', lede('Encontre a assinatura, consulte as regras de aplicação e escolha o arquivo adequado à peça que você está preparando.') +
         '<div class="folio-grid">' + ''.join(f'<a href="#p{n:02d}"><span>{n:02d}</span>{s}</a>' for n, s in toc) + '</div>')
    page('SOS Imóveis, de Barcarena', lede('A SOS Imóveis atua na venda e no aluguel de imóveis e presta serviços de reformas e manutenção. O nome identifica a empresa em qualquer uma dessas situações.') +
         split(panel('<div class="kicker">Nome público</div><div class="specimen" style="font-size:60px;margin:16px 0">SOS Imóveis</div><p>Base documental em Barcarena, Pará.</p>'),
               panel(body('Aplicações diferentes, uma assinatura', 'Uma ficha apresenta o imóvel a um interessado. Um orçamento identifica o ambiente e o serviço. Em ambos, a mesma marca mostra quem atende, e o título indica a finalidade da peça.', 'Razão social de referência: S O S IMOVEIS MANUTENCAO E REFORMAS LTDA.')))
         + note('A atuação imobiliária foi confirmada por Rodrigo para este projeto. A documentação societária segue como referência para dados cadastrais.'))
    photos = [('imovel', 'Imobiliária', 'Apresente imóveis para venda e aluguel. Oriente quem procura um imóvel e quem quer colocar seu imóvel à venda ou para alugar.'),
              ('reforma', 'Reformas', 'Detalhe pintura, alvenaria, chapisco, emboço, reboco, acabamentos e adequações conforme a intervenção.'),
              ('manutencao', 'Manutenção', 'Identifique pequenos reparos e serviços elétricos, hidráulicos ou sanitários conforme o ponto do imóvel.')]
    page('As três frentes de atuação', lede('O título de cada peça nomeia a frente. Nas peças imobiliárias, “À venda” ou “Para alugar” informa a negociação logo na primeira leitura.') +
         grid([f'<div class="canvas" style="padding:0">{photo(k, "Fotografia ilustrativa", "photo card-photo")}<div class="panel">{body(t, c)}</div></div>' for k, t, c in photos]) +
         note('Imagens ilustrativas. Serviços previstos para expansão permanecem em verificação, assim como a abrangência fora de Barcarena.'))
    page('O ponto de partida', lede('O vermelho e a leitura imediata de “SOS” atravessam as duas versões históricas. O redesenho parte desses elementos e simplifica o desenho para funcionar em uma cor e em formatos estreitos.') +
         split(panel(block(media('00-briefing-e-referencias/marca-anterior/original-recorte.jpg', 'Recorte da logo histórica'), 'sand', 260) +
                     '<p class="section-label">Original recebida em julho de 2026</p>'),
               panel(block(media('00-briefing-e-referencias/marca-anterior/assinatura-digital-2026.png', 'Versão digital de 2026'), 'canvas', 260) +
                     '<p class="section-label">Versão digital de julho de 2026</p>')) +
         note('O recorte histórico preserva o desenho da assinatura para comparação. A versão digital já usava vermelho #E30613 e preto #161616.'))
    alt = media('01-estrategia-e-direcao/alternativa-01-vaos-em-sequencia.svg', 'Alternativa de três formas em sequência')
    option_a = panel(block(brand(width=233), 'white', 130) + body('A. Pórtico aberto', 'Contorno amplo e duas massas. A cor de assinatura reaparece na placa e no avatar.') +
                     '<div class="red" style="margin-top:16px;padding:11px 15px;font-size:30px;font-weight:700">VENDE-SE</div>')
    option_b = panel(block(f'<div style="width:233px">{alt}</div>', 'white', 130) + body('B. Formas em sequência', 'Três planos inclinados criam movimento. Em miniatura, a silhueta se divide em mais partes.') +
                     '<div class="dark" style="margin-top:16px;padding:11px 15px;font-size:30px;font-weight:700">ORÇAMENTO</div>')
    page('Duas direções testadas', lede('A direção A foi desenvolvida neste kit. A forma externa e a abertura interna seguem reconhecíveis no preto e no branco, inclusive nas aplicações compactas.') +
         split(option_a, option_b) + note('As duas propostas preservam o nome. A direção B permanece como estudo para comparação.'))
    page('Da marca anterior à proposta', lede('O nome ganha espaço ao lado de uma forma única. Com isso, a assinatura funciona em cabeçalhos, e o símbolo pode ser reconhecido sozinho no avatar e no bordado.') +
         split(panel(block(media('00-briefing-e-referencias/marca-anterior/assinatura-digital-2026.png', 'Marca anterior'), 'canvas', 240) + body('Marca digital de 2026', 'Prédios, telhado, janela e arco compõem a imagem vertical.')),
               panel(block(brand(width=303), 'canvas', 240) + body('Proposta 1.0', 'Duas massas, vazios maiores e nome em dois níveis. A versão horizontal mantém a leitura em uma linha.'))) +
         note('A escolha do vermelho Telha distingue a proposta e preserva a família de cor já usada pela SOS.'))
    page('O pórtico aberto', lede('Um pórtico enquadra o espaço de entrada. Esse ponto é comum à pessoa que visita um imóvel e a quem chega para executar uma reforma ou um reparo.') +
         split(block(brand('simbolo', 'negativa', 242), 'red', 336),
               '<div class="stack" style="align-content:center">'+entry('Estrutura', 'A peça externa forma a verga e uma lateral.')+
               entry('Abertura', 'O vazio entre as duas peças preserva a leitura do pórtico em tamanho pequeno.')+
               entry('Plano interno', 'A borda inclinada dá direção ao desenho e inspira cortes e molduras nas aplicações.')+'</div>', 'wide-left'),
         'dark')
    construction = diagram_construction().replace('<svg ', '<svg style="height:340px;width:auto" ', 1)
    page('Construção do desenho', lede('O arquivo mestre usa duas formas preenchidas. O gabarito registra as dimensões do desenho e ajuda a reproduzir o espaçamento com precisão.') +
         split(f'<div style="max-height:363px;width:100%;display:grid;place-items:center;height:355px">{construction}</div>',
               '<div class="stack">'+entry('Gabarito', 'Campo de 96 × 96 unidades. O desenho ocupa 84 × 82 entre x = 6–90 e y = 8–90.')+
               entry('Espessura e abertura', 'Verga de 20 unidades. Na base, 14 unidades entre a lateral externa e o plano interno.')+
               entry('Contornos', 'Os cantos suaves usam curvas Bézier quadráticas. O símbolo e o nome são editáveis em contornos fechados.')+
               note('A grade documenta as coordenadas do mestre. Salve as derivações a partir dele.')+'</div>', 'wide-left'))
    page('Assinatura principal', lede('O símbolo em vermelho Telha fica à esquerda. O nome em Grafite usa “SOS” como leitura principal e “IMÓVEIS” como complemento.') +
         split(panel(block(brand(width=351), 'canvas', 205) + body('Sem descritor', 'É a versão de uso geral em capas, documentos, apresentações e sinalização.')),
               panel(block(brand('com-descritor', 'positiva', 350), 'canvas', 205) +
                     body('Com descritor proposto', '“Imobiliária • Reformas • Manutenção” dá o contexto completo em uma primeira apresentação. Reserve largura de pelo menos 320 px.'))) +
         note('A ordem acompanha o briefing. Em documentos de serviço, o título “Orçamento de reforma” ou “Ordem de serviço” comunica a frente, e a assinatura pode ficar sem descritor.'))
    variants = [
        ('Horizontal', 'horizontal', 'positiva', 191, 'Site, documentos e faixas'),
        ('Vertical', 'vertical', 'positiva', 66, 'Caixas estreitas em composição central'),
        ('Logotipo', 'logotipo', 'positiva', 174, 'Faixas finas com o símbolo já visível'),
        ('Positiva', 'principal', 'positiva', 169, 'Papel e superfícies claras'),
        ('Negativa', 'principal', 'negativa', 169, 'Telha e Grafite escuros'),
        ('Uma cor', 'principal', 'mono', 169, 'Carimbo e produção em uma tinta'),
        ('Reduzida', 'simbolo', 'positiva', 56, 'Ícone e bordado compacto'),
        ('Avatar e favicon', 'avatar', 'negativa', 71, 'Perfil social e aba de navegador'),
        ('Marca-d’água', 'simbolo', 'marca-dagua', 63, 'Superfície Cal ou Branca, longe do texto'),
    ]
    page('Versões e usos', lede('A finalidade da peça determina proporção, cor e quantidade de informação.') +
         '<div class="sample-matrix">'+''.join(panel(block(brand(k,m,w), 'dark' if name == 'Negativa' else 'canvas', 77) +
            f'<p><strong>{name}</strong><br>{use}</p>','mini-copy') for name,k,m,w,use in variants)+'</div>')
    page('Área de proteção', lede('Use a altura da verga como medida de respiro. Com ela, a marca fica separada de bordas, textos, fotografias e outras assinaturas.') +
         split(diagram_clear().replace('<svg ', '<svg style="width:100%;height:auto" ', 1), '<div class="stack">' + panel(body('Unidade x', 'No mestre, x = 20. Em qualquer escala, x equivale a 20/82 da altura do símbolo naquela assinatura.', 'Aplique x nos quatro lados do conjunto. Se a peça incluir descritor, meça a partir do ponto mais externo do descritor.')) +
               panel(body('Exemplo aplicado', 'Para um símbolo de 41 mm de altura, reserve 10 mm livres em cada lado da assinatura.'), 'sand') + '</div>', 'wide-left') +
         note('O arquivo de logo é recortado no desenho. A área de proteção é reservada no layout.'))
    rows = [(name, f'{v[0]} × {v[1]}', {'principal':'Nome em dois níveis','horizontal':'Nome em uma linha','vertical':'Composição central',
              'logotipo':'Nome sem símbolo','simbolo':'Duas massas','com-descritor':'Descritor abaixo'}[name]) for name,v in SPECS.items()]
    page('Proporções e alinhamentos', lede('Essas são as proporções dos arquivos sem respiro. Redimensione cada versão por um único fator.') +
         split(panel(tbl(('Versão', 'Gabarito', 'Composição'), rows)),
               '<div class="stack">' + block(brand('horizontal', 'positiva', 310), 'canvas', 120) +
               block(brand('vertical', 'positiva', 99), 'sand', 150) + '</div>', 'wide-left') +
         note('Alinhe os blocos ao grid da peça. Para mudar de proporção, escolha outra assinatura da família.'))
    strips = '<div style="display:flex;align-items:end;gap:24px;min-height:98px">' + ''.join(
        f'<figure style="min-width:61px">{brand("simbolo", "positiva", n)}<figcaption style="margin-top:8px;font-size:12px">{n} px</figcaption></figure>'
        for n in (16, 20, 24, 32, 48, 64)) + '</div>'
    page('Tamanhos mínimos', lede('A largura de referência parte da leitura em tela de 1×. Ao reduzir abaixo do mínimo da assinatura, use o símbolo. Confira uma prova física para cada processo de impressão ou bordado.') +
         split(panel('<h3>Símbolo em escala real</h3>'+strips+'<p style="margin-top:14px">O favicon dedicado usa branco em fundo Telha e tem exportações de 16, 32 e 48 px.</p>' +
                     '<div style="display:flex;align-items:center;gap:13px;margin-top:16px">'+''.join(brand('favicon','negativa',n) for n in (16,32,48))+'</div>'),
               panel(tbl(('Versão', 'Tela', 'Impresso*'), [(n.replace('-', ' '), f'{a} px', f'{b} mm') for n,(a,b) in MINS.items()]))) +
         note('*Largura preliminar de reprodução. Ajuste após a prova física e a verificação de detalhes na técnica escolhida.'))
    swatch = '<div class="swatches">' + ''.join(
        f'<div class="swatch" style="background:{P[k]};color:{"#fff" if k in {"telha","grafite","cinza"} else "#211f1e"}"><strong>{COLOR_NAMES[k]}</strong><span>{P[k]} · {", ".join(map(str, v["rgb"]))}</span></div>'
        for k,v in tokens()['cores'].items() if k in COLOR_NAMES) + '</div>'
    comb = [(f'{a.title()} em {b.title()}', f'{contrast["razao"]:.2f}:1'.replace('.', ','), 'Usar branco ou Cal sobre o fundo escuro' if (a,b) == ('telha','grafite') else 'Texto regular') for contrast in tokens()['contraste_srgb'] for a,b in [(contrast['texto'],contrast['fundo'])]]
    page('Cores e contraste', lede('Telha assina. Grafite sustenta a leitura. Cal e Areia ajudam a organizar fundos, margens e tabelas. Cinza é usado no texto secundário.') +
         swatch + '<div style="margin-top:15px">' + tbl(('Combinação', 'Contraste sRGB', 'Aplicação'), comb) + '</div>' +
         note('Branco #FFFFFF e Preto #000000 completam as versões de uma cor. Para impressão, converta a partir de sRGB com o perfil ICC fornecido para o substrato e confira a prova.'))
    page('Instrument Sans', lede('A família foi escolhida para a marca, os anúncios e as interfaces. Os modelos Word usam Arial para conservar a edição e a abertura sem instalação adicional.') +
         split(panel('<div class="kicker">Amostra</div><div class="specimen">Imóveis,<br>reformas e<br>manutenção.</div><p style="font-size:21px;font-weight:650">ÁÀÃÂ Ç ÉÊ Í ÓÔÕ Ú · 0123456789 · R$ · m²</p>'),
               '<div class="stack">' + entry('Marca em contornos', 'Instrument Sans 700 em SOS e 650 no nome. Os ajustes de escala e espaçamento pertencem à assinatura vetorial.')+
               entry('Textos editáveis', 'Títulos 700, subtítulos 600, textos 400–500. Entrelinha de 1,5 no corpo digital. Para legendas, mantenha tamanho e contraste suficientes.')+
               entry('Arquivos de fonte', 'TTF para instalação e WOFF2 para web. A licença SIL OFL 1.1 acompanha a fonte.')+'</div>', 'wide-left'))
    page('Ordem de leitura', lede('A informação que orienta a ação recebe o maior tamanho. A assinatura identifica a SOS, e a camada seguinte responde às perguntas de quem viu a peça.') +
         split(panel('<div class="kicker">Placa imobiliária</div><div style="margin:16px 0">'+brand('horizontal', 'negativa', 210)+'</div>'+
                     '<div style="color:white;font-weight:700;font-size:58px;letter-spacing:-.04em">VENDE-SE</div><p style="color:white">[Contato autorizado] · [Referência]</p>', 'red'),
               panel('<div class="kicker">Documento de serviço</div><div style="margin:16px 0">'+brand('horizontal', 'positiva', 210)+'</div>'+
                     '<div style="font-weight:700;font-size:42px;letter-spacing:-.04em">Ordem de serviço</div><p>[Cliente] · [Imóvel] · [Escopo autorizado]</p>')) +
         note('Textos informativos, valores e condições ficam fora da assinatura. Em páginas e formulários, use títulos e rótulos persistentes.'))
    icons = [panel(block(media(f'06-elementos-graficos/icones/{id}.svg', t), 'canvas', 88) + body(t, c)) for id, t, c in [
        ('imobiliaria', 'Imobiliária', 'Use o rótulo À venda ou Para alugar para indicar a negociação.'),
        ('reformas', 'Reformas', 'Combine o ícone de pintura com um título que especifique o serviço.'),
        ('manutencao', 'Manutenção', 'O ícone de ferramenta acompanha a descrição do reparo.')]]
    page('Elementos gráficos', lede('Rótulos e ícones indicam cada frente. A mesma linha horizontal organiza fichas, placas e documentos, mantendo um ponto de alinhamento comum.') +
         grid(icons) + split(panel('<p><strong>Moldura opcional</strong> · Use os cortes nas bordas da foto, afastados dos elementos que descrevem o imóvel.</p>'+
                            media('06-elementos-graficos/moldura-fotografia.svg','Traçado da moldura', 'moldura').replace('<img ', '<img style="height:61px;width:auto;background:#57504A;margin-top:9px" ',1)),
                            panel('<p><strong>Padrão de pórticos</strong> · Use Areia sobre Cal ou em fundos amplos, longe de dados e textos.</p>'+
                            media('06-elementos-graficos/padrao-porticos.svg','Módulo de pórticos repetidos').replace('<img ', '<img style="height:61px;width:auto;background:#F6F1E9;margin-top:9px" ',1))) +
         note('As formas, a moldura editável, os ícones e o padrão estão em 06-elementos-graficos.'))
    page('Fotografias', lede('Mostre a entrada, os ambientes e os detalhes que ajudam o leitor a se orientar. No serviço, registre o ponto de intervenção e descreva o que cada imagem documenta.') +
         grid([f'<div class="canvas">{photo(k, "Foto ilustrativa", "photo card-photo")}<div class="panel">{body(t, c)}</div></div>' for k,t,c in [
             ('imovel', 'Imóvel', 'Comece pela fachada ou pelo ambiente mais representativo. Mantenha a perspectiva natural.'),
             ('reforma', 'Intervenção', 'Se a peça usar antes e depois, repita o ângulo e indique datas e etapas.'),
             ('manutencao', 'Detalhe', 'Mostre a peça, o local e a condição relevante para o serviço.')]]) +
         note('As três imagens desta página são simuladas. Em anúncios e registros de execução, use fotografias autorizadas e específicas do caso.'))
    mut = grid([block(brand('principal','positiva',235),'white',204), block(brand('principal','negativa',235),'dark',204), block(brand('principal','negativa',235),'red',204)])
    page('Aplicações sobre fundos', lede('Use a positiva em superfícies claras e a negativa em Telha ou Grafite. Em fotografias, escolha uma área de contraste estável ou aplique um painel sólido atrás da marca.') +
         mut + split(panel(body('Superfície clara', 'Em papel branco e Cal, mantenha Telha no símbolo e Grafite no nome. A versão preta cobre materiais de uma tinta.')),
                     panel(body('Marca-d’água', 'O símbolo tem 12% de opacidade. Reserve áreas vazias, como o rodapé de uma capa editorial.'))) +
         note('Para fotos e tecidos, teste a leitura com a iluminação e o acabamento esperados.'))
    examples = [('Excesso de largura', '<div style="transform:scaleX(1.28)">'+brand(width=174)+'</div>', 'Redimensione na proporção do arquivo.'),
                ('Contraste insuficiente', brand('simbolo','positiva',86), 'Escolha a versão branca em Grafite.'),
                ('Área de proteção ocupada', '<div style="border:2px solid #A42537">'+brand(width=196)+'</div>', 'Afaste textos, linhas, molduras e bordas da marca.')]
    page('Usos a evitar', lede('Antes de aprovar a peça, compare a aplicação com o arquivo mestre e com a versão adequada ao fundo.') +
         grid([panel(block(vis, 'dark' if idx == 1 else 'sand', 162) + body(t, desc)) for idx,(t,vis,desc) in enumerate(examples)]) +
         note('Evite ainda girar a assinatura, adicionar sombras, substituir as cores ou remontar o nome com texto digitado.'))
    paths = [('À venda', '07-imobiliaria/venda/imovel-a-venda-feed.png'), ('Para alugar', '07-imobiliaria/locacao/imovel-para-alugar-feed.png'),
             ('Carrossel', '07-imobiliaria/carrossel/01-abertura.png')]
    page('Divulgação de imóveis', lede('Identifique a negociação, mostre o imóvel e deixe um caminho claro até o atendimento. Preencha preço, área, características, localização autorizada e referência com dados conferidos.') +
         '<div class="gallery">'+''.join(frame(t,p) for t,p in paths)+'</div>' +
         note('Modelos demonstrativos. A ficha de imóvel em Word e a apresentação de oportunidade completam as peças de divulgação.'))
    paths = [('Ficha de imóvel', 'ficha-de-imovel'), ('Orçamento', 'orcamento-de-reforma'), ('Ordem de serviço', 'ordem-de-servico'), ('Relatório fotográfico', 'relatorio-fotografico')]
    page('Documentos editáveis', lede('Da ficha de imóvel ao relatório de execução, marca e cabeçalho identificam a SOS. As tabelas recebem os dados da situação e deixam o conteúdo fácil de conferir.') +
         '<div class="gallery">'+''.join(frame(t, '17-mockups-e-previas/documentos/'+p+'.png') for t,p in paths)+'</div>' +
         note('Abra o DOCX para preencher. Confira o PDF de prova para ver posição, legibilidade e campos. Na assinatura de e-mail, use o HTML e consulte a prévia PNG.'))
    avatar = f'<div style="width:123px;height:123px;border-radius:50%;overflow:hidden;margin:0 auto">{brand("avatar","negativa",123)}</div>'
    fb = media('11-redes-sociais/facebook/capa-pagina-851x315.jpg', 'Capa de página Facebook')
    story = media('11-redes-sociais/whatsapp/status-reformas.png', 'Status de reforma')
    page('Redes sociais', lede('O símbolo centralizado identifica a SOS no recorte circular. Conserve título e contato no miolo das peças verticais e verifique a posição dos controles na prévia da conta.') +
         split('<div class="stack">'+panel(avatar+'<p class="section-label">Avatar com simulação circular</p>')+
               panel(fb+'<p class="section-label">Capa de Página. Confira deslocamento e sobreposição do avatar.</p>')+'</div>',
               '<figure class="canvas" style="padding:12px;display:grid;place-items:center">'+story.replace('<img ', '<img style="max-height:328px;width:auto" ',1)+'</figure>', 'wide-right') +
         note('Arquivos específicos por canal em 11-redes-sociais. Guias do Meta e do WhatsApp constam em 00-briefing-e-referencias.'))
    page('Uniformes e identificação', lede('No atendimento, o símbolo pode entrar no peito da polo. Na execução, a assinatura nas costas facilita a leitura a distância. Crachá e texto de função cuidam da identificação pessoal.') +
         '<div class="gallery">'+''.join(frame(t,'17-mockups-e-previas/'+p+'.png') for t,p in [('Camiseta', 'camiseta-frente'), ('Polo', 'polo-frente'), ('Uniforme técnico', 'uniforme-costas')])+'</div>' +
         note('Simulações de posicionamento. Os vetores incluem peito, costas e boné. Confirme cor do tecido, técnica, prova de bordado ou impressão e posição com o fornecedor.'))
    page('Identificação de veículo', lede('Na lateral, a marca e o serviço ocupam a área de leitura principal. O contato entra em um bloco separado. As medidas do veículo determinam as larguras de corte.') +
         split(frame('Lateral ilustrativa', '17-mockups-e-previas/veiculo-lateral.png'),
               '<div class="stack">'+entry('Porta', 'A arte-base de 500 mm serve como ponto de partida. Ajuste às dimensões livres da porta.')+
               entry('Instalação', 'Posicione sobre superfície plana e mantenha distância de maçanetas, vincos e junções.')+
               entry('Produção', 'O modelo e as cotas reais orientam a arte para recorte ou vinil impresso.')+'</div>', 'wide-left') +
         note('A elevação é ilustrativa. Registre a largura útil e confirme o posicionamento de cada lateral antes de produzir.'))
    page('Fachada e placas', lede('A fachada identifica a SOS. A placa de imóvel sinaliza a negociação e encaminha o contato. A sinalização direcional combina seta e destino legível.') +
         '<div class="gallery">'+''.join(frame(t,'17-mockups-e-previas/'+p+'.png') for t,p in [('Fachada ilustrativa','fachada-elevacao'),('Placa em imóvel fictício','placa-venda-contexto')])+'</div>' +
         note('Venda, aluguel e placa institucional têm arte-base de 600 × 400 mm. Fachada e sinalização dependem de medidas, material, fixação e condições do local.'))
    page('Site e sistema', lede('A navegação proposta distingue imóveis à venda, imóveis para alugar, reformas, manutenção e contato. A pessoa pode escolher o assunto antes de abrir uma ficha ou a área de atendimento.') +
         '<div class="gallery">'+frame('Desktop · 1440 px','16-site-e-sistema/previas/desktop-1440.png')+frame('Celular · 390 px','16-site-e-sistema/previas/celular-390.png')+'</div>' +
         note('Referência local e kit de ativos. Os arquivos incluem SVGs, favicons, WOFF2, cores, ícones, botões e exemplos de formulário.'))
    page('Identidade verbal', lede('Apresente a informação que a pessoa precisa para agir. Use o nome da frente, descreva a situação e indique um próximo passo que possa ser atendido.') +
         grid([panel(body('Imobiliária', '“Quer conhecer este imóvel? Informe a referência e solicite informações sobre preço, condições e visita.”')),
               panel(body('Reformas', '“Conte quais ambientes você quer reformar e o acabamento que pretende. A descrição ajuda a preparar o orçamento.”')),
               panel(body('Manutenção', '“Descreva o ponto que precisa de reparo e, se puder, envie uma foto autorizada do local.”'))]) +
         split(panel(body('Bio proposta','Venda e aluguel de imóveis. Reformas e manutenção em Barcarena / PA. Solicite informações pelo contato do perfil.')),
               panel(body('Slogan em avaliação','“Um imóvel, diferentes momentos.” Use em material institucional se for aprovado.'))) +
         note('Em anúncios, use atributos verificáveis. Em serviços realizados, identifique a etapa mostrada nas imagens e o que foi executado.'))
    page('Da criação ao uso', lede('Abra o catálogo visual para encontrar a peça. Use o mestre vetorial em novas aplicações e preserve os arquivos-fonte ao salvar modelos preenchidos.') +
         split(panel(tbl(('Preciso de', 'Onde procurar'), [
           ('Logotipo e sinalização', '02-marca-mestre · 19-exportacoes · 14-fachada-e-sinalizacao'),
           ('Anúncios e placas', '07-imobiliaria'), ('Orçamentos e OS', '08-reformas-e-manutencao'),
           ('Canais e site', '11-redes-sociais · 16-site-e-sistema'), ('Histórico e fontes', '00-briefing-e-referencias · LICENSES.md'),
           ('Arquivo por arquivo', 'catalogo-visual.html · mapa-dos-arquivos.csv') ])),
               panel(body('Estado criativo', 'Proposta 1.0. A direção A, o descritor, as cores e o slogan ficam em avaliação.')+
                     '<br>'+body('Estado técnico', 'Ativos, modelos, provas e arquivos-fonte no kit. O relatório de qualidade registra o método de conferência.')+
                     '<br>'+body('Estado de aplicação', 'Provas locais. Adoção e produção dependem da revisão da SOS e dos dados de cada peça.')), 'wide-left') +
         note('Confirme contatos, fotos, identificação profissional aplicável, medidas e prove a reprodução física com o fornecedor.'))
    assert len(PAGES) == 30, len(PAGES)
    html_doc(MANUAL, 'Manual de identidade visual | SOS Imóveis', ''.join(PAGES), BASE)
    queue(MANUAL, '18-manual/manual-identidade-visual-sos-imoveis-v1.pdf', 1168, 820)


def html_doc(source, title, html_body, css):
    write(source, f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><link rel="stylesheet" href="{ref(source, '05-tipografia/web/fontes.css')}"><style>{css}</style></head>
<body>{html_body}</body></html>''')


def board():
    css = BASE + '''
@page{size:400mm 280mm;margin:0}
.board{margin:0;width:400mm;height:280mm;padding:44px 48px;display:grid;grid-template-rows:auto 1fr auto;gap:20px}
.board-head,.board-foot{display:flex;justify-content:space-between;align-items:center;padding:0 0 14px;border-bottom:1px solid #cbbfb4}
.board-foot{padding:12px 0 0;border:0;border-top:1px solid #cbbfb4;font-size:15px;color:#57504a}
.board-grid{display:grid;grid-template-columns:1fr 1.04fr .76fr;grid-template-rows:420px 398px;gap:16px}
.board-grid>div{overflow:hidden;position:relative}.board-grid .photo{height:100%;width:100%;object-fit:cover}.board-grid .inside{padding:31px}
.board-grid .seal{display:grid;align-content:center}.board-grid .seal h1{font-size:70px;margin:25px 0;line-height:.93}.board-grid .seal p{font-size:18px}
.board-grid .caption{position:absolute;bottom:12px;right:12px;background:#211f1e;color:#fff;padding:8px 10px;font-size:12px}
.board-grid .tones{display:grid;grid-template-columns:1fr 1fr;gap:9px;margin-top:20px}.board-grid .tones div{padding:12px;font-size:13px}
.board-grid .apps{display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:18px;place-items:center}.board-grid .apps img{height:350px;object-fit:contain;width:100%}
'''
    brandarea = '<div class="red inside seal">' + brand('principal','negativa',360) + '<h1>Identidade<br>visual</h1><p>Imobiliária · Reformas · Manutenção</p></div>'
    imagearea = '<div style="grid-column:span 2">' + picture(BOARD, 'imovel', 'Fachada de imóvel fictício', 'photo') + '<div class="caption">Fotografia ilustrativa</div></div>'
    pref = '<div class="inside canvas"><div class="kicker">Desenho e assinatura</div><div style="margin:25px 0 20px">'+brand('horizontal','positiva',347)+'</div><p>Uma assinatura para venda, aluguel, reformas e manutenção. O nome da frente aparece em cada peça.</p><div class="tones">'
    pref += ''.join(f'<div style="background:{P[k]};color:{"white" if k in {"telha","grafite"} else "#211f1e"}">{COLOR_NAMES[k]}<br>{P[k]}</div>' for k in ('telha','grafite','cal','areia')) + '</div><p style="margin-top:17px"><strong>Instrument Sans</strong> · Títulos, textos e interface</p></div>'
    gallery = '<div class="apps sand">' + figure(BOARD, '07-imobiliaria/venda/imovel-a-venda-feed.png', 'Anúncio de venda') + figure(BOARD,'17-mockups-e-previas/documentos/orcamento-de-reforma.png','Orçamento de reforma') + '</div>'
    physical = '<div class="inside canvas"><div class="kicker">Aplicação física</div><div style="margin-top:18px">'+figure(BOARD,'17-mockups-e-previas/placa-venda-contexto.png','Simulação de placa de venda')+'</div><p style="margin-top:12px">Simulação de placa. O contato fica separado da marca.</p></div>'
    html_doc(BOARD, 'Prancha-resumo | SOS Imóveis',
             '<section class="print-page board"><header class="board-head">'+brand('horizontal','positiva',212)+'<span class="kicker">Proposta de reformulação · 1.0</span></header><div class="board-grid">'+brandarea+imagearea+pref+gallery+physical+'</div><footer class="board-foot"><span>Barcarena / PA · 10 de dezembro de 2026</span><span>Conceito, paleta e aplicações demonstrativas</span></footer></section>', css)
    queue(BOARD, '18-manual/prancha-resumo-sos-imoveis.pdf', 1512, 1059)
    queue(BOARD, '18-manual/prancha-resumo-sos-imoveis.png', 1512, 1059)


def catalog():
    css = '''
*{box-sizing:border-box}body{margin:0;font-family:"Instrument Sans",Arial,sans-serif;background:#f6f1e9;color:#211f1e}
main{max-width:1260px;margin:auto;padding:40px 28px 70px}a{color:#852033;text-underline-offset:3px}a:focus-visible{outline:3px solid #a42537}
header{background:#a42537;color:white;padding:37px 46px 42px}header a{color:white}header svg{width:208px;height:auto}h1{margin:32px 0 8px;font-size:clamp(42px,7vw,80px);line-height:1;letter-spacing:-.045em}header p{max-width:68ch;line-height:1.5}
nav{margin:27px 0;display:flex;gap:11px 19px;flex-wrap:wrap}nav a{font-weight:700}h2{font-size:36px;margin:46px 0 15px;letter-spacing:-.035em}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(245px,100%),1fr));gap:13px}.item{display:grid;grid-template-rows:180px auto;background:white}
.preview{height:180px;background:#e6dbce;display:grid;place-items:center;overflow:hidden;padding:14px}.preview img{width:100%;height:100%;object-fit:contain}.preview svg{width:70%;height:auto;max-height:147px}.summary{padding:18px}.summary strong{font-size:19px}.summary p{font-size:15px;line-height:1.5;margin:8px 0}
.links{display:flex;gap:14px;flex-wrap:wrap;font-weight:650;margin-top:10px}
'''
    groups = [
        ('marca', 'Marca e arquivos de referência', [
            ('Assinatura principal', '19-exportacoes/png/sos-principal-positiva-fundo-cal.png', '19-exportacoes/svg/sos-principal-positiva.svg', '19-exportacoes/pdf/sos-principal-positiva.pdf', 'Contornos vetoriais para fundo claro. Largura mínima de 120 px ou 30 mm.'),
            ('Assinatura negativa', '19-exportacoes/png/sos-principal-negativa-fundo-telha.png', '19-exportacoes/svg/sos-principal-negativa.svg', '19-exportacoes/pdf/sos-principal-negativa.pdf', 'Logo branca para fundos escuros uniformes.'),
            ('Manual de identidade', '18-manual/prancha-resumo-sos-imoveis.png', MANUAL, '18-manual/manual-identidade-visual-sos-imoveis-v1.pdf', '30 páginas com versões, regras de aplicação, comunicação e produção.')]),
        ('imoveis', 'Imobiliária', [
            ('Venda', '07-imobiliaria/venda/imovel-a-venda-feed.png', '07-imobiliaria/venda/imovel-a-venda-feed.svg', '07-imobiliaria/venda/imovel-a-venda-feed.png', 'Modelo 1080 × 1350 px. Inserir foto autorizada e condições.'),
            ('Aluguel', '07-imobiliaria/locacao/imovel-para-alugar-feed.png', '07-imobiliaria/locacao/imovel-para-alugar-feed.svg', '07-imobiliaria/locacao/imovel-para-alugar-feed.png', 'Modelo de feed. Preencher valor, periodicidade, características e contato.'),
            ('Ficha', '17-mockups-e-previas/documentos/ficha-de-imovel.png','07-imobiliaria/fichas-de-imoveis/ficha-de-imovel.docx','07-imobiliaria/fichas-de-imoveis/ficha-de-imovel.pdf','Modelo editável A4 com fotografia, atributos e referência.'),
            ('Placa', '17-mockups-e-previas/placa-venda-contexto.png','07-imobiliaria/placas/placa-vende-se-600x400mm.svg','07-imobiliaria/placas/placa-vende-se-600x400mm.pdf','Arte-base nominal 600 × 400 mm. Inserir dados e confirmar produção.')]),
        ('servicos', 'Reformas e manutenção', [
            ('Orçamento de reforma','17-mockups-e-previas/documentos/orcamento-de-reforma.png','08-reformas-e-manutencao/orcamentos/orcamento-de-reforma.docx','08-reformas-e-manutencao/orcamentos/orcamento-de-reforma.pdf','A4. Escopo, itens, materiais, valores e aceite.'),
            ('Ordem de serviço','17-mockups-e-previas/documentos/ordem-de-servico.png','08-reformas-e-manutencao/ordens-de-servico/ordem-de-servico.docx','08-reformas-e-manutencao/ordens-de-servico/ordem-de-servico.pdf','A4. Registre execução autorizada, ocorrências e conclusão.'),
            ('Relatório fotográfico','17-mockups-e-previas/documentos/relatorio-fotografico.png','08-reformas-e-manutencao/relatorios/relatorio-fotografico.docx','08-reformas-e-manutencao/relatorios/relatorio-fotografico.pdf','A4. Insira fotos autorizadas com data, local e descrição.')]),
        ('social','Redes sociais e site',[
            ('Perfil','11-redes-sociais/instagram/foto-de-perfil-1024.png','19-exportacoes/svg/sos-avatar.svg','11-redes-sociais/instagram/foto-de-perfil-1024.png','Símbolo centralizado para o recorte circular.'),
            ('Status','11-redes-sociais/whatsapp/status-manutencao.png','11-redes-sociais/whatsapp/status-manutencao.svg','11-redes-sociais/whatsapp/status-manutencao.png','1080 × 1920 px. Arte demonstrativa.'),
            ('Capa para Página','11-redes-sociais/facebook/capa-pagina-851x315.jpg','11-redes-sociais/facebook/capa-pagina-851x315.svg','11-redes-sociais/facebook/capa-pagina-851x315.jpg','851 × 315 px. Confira o recorte e a posição do avatar na conta.'),
            ('Interface','16-site-e-sistema/previas/desktop-1440.png','16-site-e-sistema/referencia-interface.html','16-site-e-sistema/previas/celular-390.png','Referência responsiva local e prova mobile.')]),
        ('fisicos','Papelaria, uniformes e sinalização',[
            ('Assinatura de e-mail','09-papelaria/assinatura-email-previa.png','09-papelaria/assinatura-email.html','09-papelaria/assinatura-email-previa.png','HTML para copiar após preencher nome, função e contatos.'),
            ('Polo','17-mockups-e-previas/polo-frente.png','12-uniformes/polo-peito-mono.svg','12-uniformes/polo-peito-mono.pdf','Prova de posicionamento e arte monocromática de 34 mm de largura.'),
            ('Veículo','17-mockups-e-previas/veiculo-lateral.png','13-veiculos/letreiro-porta-base.svg','13-veiculos/letreiro-porta-base.pdf','Simulação lateral e arte-base com largura nominal de 500 mm.'),
            ('Fachada','17-mockups-e-previas/fachada-elevacao.png','14-fachada-e-sinalizacao/assinatura-fachada-base.svg','14-fachada-e-sinalizacao/assinatura-fachada-base.pdf','Elevação ilustrativa e vetor para adaptação às medidas do local.')]),
    ]
    nav = ''.join(f'<a href="#{i}">{label}</a>' for i,label,_ in groups)
    content = ''
    for key, label, entries in groups:
        content += f'<section id="{key}"><h2>{label}</h2><div class="grid">'
        for name, preview, edit, output, note_ in entries:
            content += (f'<article class="item"><div class="preview">{figure(CAT, preview, name)}</div><div class="summary"><strong>{name}</strong>'
                       f'<p>{note_}</p><div class="links"><a href="{ref(CAT, edit)}">Arquivo-fonte</a><a href="{ref(CAT, output)}">Exportação ou prova</a></div></div></article>')
        content += '</div></section>'
    html_doc(CAT, 'Catálogo visual | SOS Imóveis',
        '<main><header>'+brand('horizontal','negativa',208)+'<h1>Catálogo visual</h1><p>Kit de identidade visual · Proposta 1.0 · 10/12/2026.</p>'+
        '<p><a href="mapa-dos-arquivos.csv">Consulte o mapa completo de arquivos</a> ou <a href="README.md">abra o guia de uso</a>.</p></header><nav aria-label="Ir para">'+nav+'</nav>'+content+'</main>', css)
    queue(CAT, '17-mockups-e-previas/catalogo-abertura.png', 1350, 930)


if __name__ == '__main__':
    base = ROOT / 'scripts/html-base.json'
    HTML_JOBS.extend(json.loads(base.read_text(encoding='utf-8')))
    manual()
    board()
    catalog()
    write('scripts/html.json', json.dumps(HTML_JOBS, ensure_ascii=False, indent=2) + '\n')
    print(f'{len(PAGES)} páginas do manual e {len(HTML_JOBS)} provas editoriais preparadas.')


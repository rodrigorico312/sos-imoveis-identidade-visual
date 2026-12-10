"""Referência responsiva e apresentações locais com campos editáveis."""

import json
import os
from pathlib import Path
from urllib.parse import quote

from marca import BRAND, DATE, ROOT, P, logo, write

HTML_JOBS = []


def ref(source, target):
    return quote(os.path.relpath(ROOT / target, (ROOT / source).parent).replace(os.sep, '/'))


def figure(src, target, alt='', cls=''):
    return f'<img class="{cls}" src="{ref(src, target)}" alt="{alt}">'


def picture(src, kind, alt, cls=''):
    return figure(src, f'00-briefing-e-referencias/fotografias-ilustrativas/{kind}-simulacao.jpg', alt, cls)


def queue(source, output, width=1200, height=800, full=False):
    HTML_JOBS.append({'source': source, 'output': output, 'width': width, 'height': height, 'fullPage': full})


def website():
    source = '16-site-e-sistema/referencia-interface.html'
    photo = picture(source, 'imovel', 'Casa fictícia com entrada sombreada', 'hero-photo')
    data = [
        ('venda', 'Imóveis à venda', 'Veja quais dados entram em cada ficha de venda.', 'imovel', 'imobiliaria', 'Venda'),
        ('aluguel', 'Imóveis para alugar', 'Confira tipo, localização, preço e condições de locação.', 'imovel', 'imobiliaria', 'Aluguel'),
        ('reformas', 'Reformas', 'Pintura, alvenaria, acabamentos e adequações no imóvel.', 'reforma', 'reformas', 'Reformas'),
        ('manutencao', 'Manutenção', 'Pequenos reparos, elétrica e hidráulica conforme o serviço.', 'manutencao', 'manutencao', 'Manutenção'),
    ]
    cards = ''
    for ident, label, desc, pic, glyph, short in data:
        visual = picture(source, pic, f'Imagem ilustrativa representando a frente {short}')
        icon = f'<img src="icones/{glyph}.svg" alt="" width="24" height="24">'
        action = 'Solicite informações' if ident in ('venda', 'aluguel') else 'Solicite um orçamento'
        cards += (f'<article id="{ident}" class="service"><figure>{visual}<figcaption>Imagem ilustrativa</figcaption></figure>'
                  f'<div>{icon}<h3>{label}</h3><p>{desc}</p><a href="#contato">{action} <span aria-hidden="true">↗</span></a></div></article>')
    write(source, f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SOS Imóveis | Referência de interface</title><link rel="icon" href="logos/sos-favicon.svg"><link rel="stylesheet" href="design-tokens.css">
<style>
*{{box-sizing:border-box}} html{{scroll-behavior:smooth}} body{{margin:0;background:var(--sos-cal);color:var(--sos-grafite);font-family:var(--sos-font)}}
:focus-visible{{outline:3px solid var(--sos-telha);outline-offset:4px}}
.shell{{max-width:1328px;padding-inline:var(--sos-margem);margin:auto}} img{{display:block;max-width:100%}}
header{{border-bottom:1px solid var(--sos-areia)}} header .shell{{display:flex;align-items:center;justify-content:space-between;gap:28px;min-height:84px}}
nav ul{{display:flex;align-items:center;flex-wrap:wrap;gap:12px 22px;padding:0;list-style:none;margin:0}}
a{{color:inherit}} nav a{{font-weight:600;text-decoration:none;font-size:15px}} nav a:hover{{text-decoration:underline}} nav .cta{{color:var(--sos-telha)}}
header .brand img{{width:185px}} main{{padding-top:38px}} .hero{{min-height:530px;display:grid;grid-template-columns:1fr 1fr;background:var(--sos-telha);color:#fff}}
.hero .copy{{padding:52px;align-self:center}} .kicker{{font-size:12px;font-weight:700;letter-spacing:.13em;text-transform:uppercase}}
h1,h2,h3,p,figure{{margin:0}} h1{{font-size:clamp(42px,5.2vw,77px);line-height:.99;letter-spacing:-.06em;margin:24px 0 21px}}
.hero p{{color:#fff;max-width:35ch;font-size:18px;line-height:1.5}} .hero figure{{position:relative;min-height:100%}}
.hero-photo{{width:100%;height:100%;object-fit:cover;object-position:66% 50%}} figcaption{{position:absolute;bottom:0;left:0;padding:8px 12px;background:var(--sos-grafite);color:#fff;font-size:12px}}
.actions{{display:flex;flex-wrap:wrap;align-items:center;gap:14px;margin-top:32px}} .button{{display:inline-flex;min-height:46px;align-items:center;padding:12px 16px;font-weight:700;text-decoration:none;border:1px solid #fff;color:#fff}}
.button.primary{{background:#fff;color:var(--sos-telha)}} .button:hover{{text-decoration:underline}}
.section{{margin:70px 0}} h2{{font-size:48px;letter-spacing:-.045em;margin-bottom:25px;line-height:1.05}} 
.services{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}} .service{{background:white;scroll-margin:30px;display:flex;flex-direction:column}}
.service figure{{position:relative}} .service figure img{{width:100%;height:157px;object-fit:cover}} .service>div{{padding:20px;display:grid;gap:13px}}
h3{{font-size:22px;line-height:1.08}} .service p{{line-height:1.5;color:var(--sos-cinza)}} .service a{{color:var(--sos-telha);font-weight:700;font-size:14px}}
.contact-section{{display:grid;grid-template-columns:1fr 1fr;gap:40px;padding:36px;background:var(--sos-areia)}}
.form{{display:grid;gap:14px}} label{{font-weight:600}} input,select,textarea{{width:100%;padding:10px 12px;min-height:42px;font:inherit;background:white;color:inherit;border:1px solid var(--sos-cinza);border-radius:0}}
label span{{display:block;margin-bottom:4px}} button{{background:var(--sos-telha);border:0;color:#fff;font:inherit;font-weight:700;min-height:44px;padding:10px 18px;justify-self:start}}
.form small{{color:var(--sos-cinza)}} footer{{padding:25px 0 34px;border-top:1px solid var(--sos-areia);font-size:14px;color:var(--sos-cinza)}}
@media(max-width:960px){{.services{{grid-template-columns:1fr 1fr}} .hero .copy{{padding:32px}} header .shell{{padding-block:20px;flex-wrap:wrap}}}}
@media(max-width:650px){{.hero,.contact-section{{grid-template-columns:1fr}} .hero figure{{min-height:255px}} .hero-photo{{height:255px}} .hero .copy{{padding:28px 24px 32px}} main{{padding-top:20px}} .section{{margin:46px 0}} h2{{font-size:37px}} .services{{grid-template-columns:1fr}} .contact-section{{padding:24px;gap:14px}} nav ul{{gap:9px 16px}}}}
</style></head>
<body><header><div class="shell"><a class="brand" href="#inicio" aria-label="SOS Imóveis, início"><img src="logos/sos-horizontal-positiva.svg" alt="SOS Imóveis"></a>
<nav aria-label="Navegação principal"><ul><li><a href="#venda">À venda</a></li><li><a href="#aluguel">Para alugar</a></li><li><a href="#reformas">Reformas</a></li><li><a href="#manutencao">Manutenção</a></li><li><a class="cta" href="#contato">Contato</a></li></ul></nav></div></header>
<main id="inicio" class="shell"><section class="hero" aria-label="SOS Imóveis">
<div class="copy"><p class="kicker">SOS Imóveis em Barcarena / PA</p><h1>Venda e aluguel<br>de imóveis</h1><p>Conheça também a frente de reformas e manutenção da SOS Imóveis.</p>
<div class="actions"><a class="button primary" href="#venda">Imóveis à venda</a><a class="button" href="#aluguel">Imóveis para alugar</a></div></div>
<figure>{photo}<figcaption>Imagem ilustrativa</figcaption></figure></section>
<section class="section" aria-labelledby="escolha"><h2 id="escolha">Como podemos ajudar?</h2><div class="services">{cards}</div></section>
<section class="section contact-section" id="contato">
<div><h2>Fale com a SOS</h2><p>Escolha o assunto e descreva o que você procura.</p></div>
<form class="form" aria-label="Demonstração do formulário"><label><span>Assunto</span><select name="assunto"><option>Venda de imóvel</option><option>Aluguel de imóvel</option><option>Reforma</option><option>Manutenção</option></select></label><label><span>Nome</span><input placeholder="Seu nome"></label>
<label><span>Mensagem</span><textarea placeholder="Conte o que você procura" rows="3"></textarea></label><button type="button" disabled>Enviar solicitação</button><small>Formulário ilustrativo sem envio.</small></form>
</section></main><footer><div class="shell">SOS Imóveis em Barcarena / PA · Referência visual local · Proposta 1.0</div></footer></body></html>''')
    queue(source, '16-site-e-sistema/previas/desktop-1440.png', 1440, 1040)
    queue(source, '16-site-e-sistema/previas/celular-390.png', 390, 1030)


DECK_CSS = '''
@page{size:13.333333in 7.5in;margin:0}
*{box-sizing:border-box}body{margin:0;background:#dfd7cd;font-family:"Instrument Sans",Arial,sans-serif;color:#211f1e}
img{display:block;width:100%} a{color:inherit} p,h1,h2,h3,figure{margin:0} h1,h2{letter-spacing:-.05em;line-height:.99}
h1{font-size:92px;margin:22px 0} h2{font-size:65px;margin-bottom:22px}
.print-page{width:1280px;height:720px;background:#f6f1e9;position:relative;overflow:hidden;margin:24px auto;padding:53px 65px}
.page-body{max-height:554px}.page-footer{position:absolute;bottom:26px;left:65px;right:65px;display:flex;justify-content:space-between;border-top:1px solid #c2b5a9;padding-top:14px;font-size:13px;color:#57504a}
.top{display:flex;align-items:center;justify-content:space-between;margin-bottom:40px}.top img{width:185px}.eyebrow{font-size:13px;letter-spacing:.15em;text-transform:uppercase;font-weight:700;color:#a42537}
.cover{background:#a42537;color:white;display:grid;grid-template-columns:1fr 1fr;gap:42px;padding-top:70px}.cover h1{font-size:88px}.cover p{font-size:22px;max-width:29ch;line-height:1.38}
.cover .eyebrow,.cover .page-footer{color:white}.cover .page-footer{border-color:#ce7d86}.cover .brand svg{width:235px;height:auto;margin-bottom:48px}
.cover figure{overflow:hidden;height:540px;position:relative}.cover figure img,.split figure img{height:100%;object-fit:cover}.cover figcaption,.split figcaption{position:absolute;bottom:0;left:0;background:#211f1e;color:white;padding:9px 13px;font-size:13px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:46px}.split figure{position:relative;height:435px;overflow:hidden}.split p{font-size:23px;line-height:1.4;margin-bottom:15px}
.strip{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:28px}.card{padding:23px;background:#fff;min-height:150px}.card h3{font-size:25px;margin-bottom:12px}.card p{font-size:17px;line-height:1.4}
.strip.has-photos .card{padding:0}.strip.has-photos img{height:177px;object-fit:cover}.card .caption{padding:18px}
.editorbar{position:sticky;top:0;background:#211f1e;color:white;padding:12px 20px;z-index:9;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.editorbar button{font:inherit;padding:6px 11px;border:1px solid #f6f1e9;background:#f6f1e9;color:#211f1e;cursor:pointer}.editorbar span{margin-left:6px;font-size:14px}
[contenteditable=true]{outline:2px dashed #a42537;outline-offset:3px}.cover [contenteditable=true]{outline-color:#f6f1e9}.field{font-weight:650}
.list{list-style:none;padding:0}.list li{border-bottom:1px solid #e6dbce;padding:14px 0;font-size:20px}
.note{font-size:14px;color:#57504a;margin-top:15px;line-height:1.4}.frame{background:#e6dbce;padding:30px;height:336px;display:grid;place-items:center;font-size:20px;color:#57504a}
@media print{html,body{background:white}.editorbar{display:none}.print-page{width:1280px;height:720px;break-after:page;margin:0;print-color-adjust:exact;-webkit-print-color-adjust:exact}.print-page:last-of-type{break-after:auto}[contenteditable=true]{outline:none}}
'''


def field(value):
    return f'<span class="field" data-editable>[{value}]</span>'


def editbar():
    return '''<aside class="editorbar"><button id="edit" type="button">Editar campos</button><button id="pdf" type="button">Imprimir / PDF</button><button id="save" type="button">Salvar cópia HTML</button><span>Para manter as imagens, guarde a cópia HTML na mesma pasta do modelo.</span></aside>
<script>
document.getElementById("edit").onclick = function () {
  const on = this.getAttribute("aria-pressed") !== "true";
  this.setAttribute("aria-pressed", String(on));
  this.textContent = on ? "Encerrar edição" : "Editar campos";
  document.querySelectorAll("[data-editable]").forEach(f => f.contentEditable = on ? "plaintext-only" : "false");
};
document.getElementById("pdf").onclick = () => window.print();
document.getElementById("save").onclick = () => {
  const root = document.documentElement.cloneNode(true);
  root.querySelectorAll("[contenteditable]").forEach(el => el.removeAttribute("contenteditable"));
  const edit = root.querySelector("#edit");
  edit.removeAttribute("aria-pressed");
  edit.textContent = "Editar campos";
  const url = URL.createObjectURL(new Blob(["<!doctype html>\\n",root.outerHTML], {type:"text/html;charset=utf-8"}));
  const a = document.createElement("a"); a.href = url; a.download = "apresentacao-preenchida.html"; a.click();
  setTimeout(() => URL.revokeObjectURL(url),1000);
};
</script>'''


def deck(source, title, sub, photo, content, cover_safe_label='Foto ilustrativa'):
    pages = []
    foot = '<span>SOS IMÓVEIS · MODELO DEMONSTRATIVO</span><span>{:02d} / {:02d}</span>'
    count = len(content) + 1
    cover = (f'<section class="print-page cover"><div class="page-body"><div class="brand">{logo("horizontal", "negativa")}</div>'
             f'<div class="eyebrow">{sub}</div><h1>{title}</h1><p>Imobiliária · Reformas · Manutenção</p></div>'
             f'<figure>{photo}<figcaption>{cover_safe_label}</figcaption></figure><footer class="page-footer">{foot.format(1, count)}</footer></section>')
    brand = figure(source, '19-exportacoes/svg/sos-horizontal-positiva.svg', 'SOS Imóveis')
    for j, (kicker, heading, body) in enumerate(content, 2):
        pages.append(f'<section class="print-page"><div class="page-body"><div class="top">{brand}<span class="eyebrow">{kicker}</span></div><h2>{heading}</h2>{body}</div><footer class="page-footer">{foot.format(j,count)}</footer></section>')
    write(source, f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SOS Imóveis | {title}</title><link rel="stylesheet" href="{ref(source, '05-tipografia/web/fontes.css')}"><style>{DECK_CSS}</style></head><body>{editbar()}{cover}{''.join(pages)}</body></html>''')
    queue(source, source.replace('.html', '.pdf'), 1360, 840)


def deck_cards(items):
    return '<div class="strip">' + ''.join(f'<div class="card"><h3>{heading}</h3><p>{copy}</p></div>' for heading, copy in items) + '</div>'


def photos_strip(source):
    return '<div class="strip has-photos">' + ''.join(
        f'<div class="card">{picture(source, kind, "Foto ilustrativa")}<div class="caption"><h3>{label}</h3><p>{desc}</p></div></div>'
        for kind, label, desc in [('imovel', 'Imobiliária', 'Venda e aluguel de imóveis.'), ('reforma', 'Reformas', 'Pintura, alvenaria e acabamentos.'),
                                   ('manutencao', 'Manutenção', 'Reparos, elétrica e hidráulica conforme o escopo.')]) + '</div>'


def decks():
    s = '10-apresentacoes/apresentacao-institucional.html'
    deck(s, 'SOS Imóveis', 'Apresentação institucional', picture(s, 'imovel', 'Entrada de um imóvel fictício'), [
        ('Atuação', 'Três frentes de atendimento', photos_strip(s)),
        ('Imobiliária', 'Comprar, vender ou alugar', deck_cards([('Interessados', 'Informe que tipo de imóvel procura e a localização de interesse.'),
             ('Proprietários', 'Apresente o imóvel que deseja vender ou alugar.'), ('Próximo passo', 'Solicite informações ou combine a visita com o atendimento.')])),
        ('Serviços', 'Reformas e manutenção', deck_cards([('Reformas', 'Descreva o ambiente e a melhoria desejada.'), ('Manutenção', 'Informe o ponto do imóvel que precisa de reparo.'),
              ('Orçamento', 'A descrição inicial ajuda a definir o escopo e os próximos passos.')])),
        ('Contato', 'Fale com a SOS Imóveis', f'<p style="font-size:29px">Barcarena / PA</p><ul class="list"><li>{field("Contato autorizado")}</li><li>{field("E-mail ou link autorizado")}</li></ul>'),
    ])
    s = '10-apresentacoes/apresentacao-comercial-servicos.html'
    deck(s, 'Reformas e manutenção', 'Apresentação comercial', picture(s, 'reforma', 'Pintura simulada em espaço imobiliário'), [
        ('Serviços', 'O que precisa ser feito?', deck_cards([('Pintura e acabamento', 'Descreva a superfície e o acabamento desejado.'),
                   ('Alvenaria e adequações', 'Indique as áreas a melhorar e o uso previsto.'), ('Reparos e instalações', 'Informe o item e o ponto da instalação elétrica ou hidráulica.')])),
        ('Proposta', 'Definição do escopo', f'<ul class="list"><li>Imóvel e ambiente &nbsp; {field("Local e ambiente autorizados")}</li><li>Serviços e exclusões &nbsp; {field("Atividades, materiais e limites")}</li><li>Condições &nbsp; {field("Prazo, valores e forma de pagamento")}</li></ul>'),
        ('Atendimento', 'Solicite um orçamento', f'<p style="font-size:24px;max-width:44ch">Envie a descrição do serviço e, quando possível, fotos autorizadas do local.</p><ul class="list"><li>{field("Nome do responsável")}</li><li>{field("Contato autorizado")}</li></ul>'),
    ])
    s = '07-imobiliaria/oportunidades/apresentacao-de-oportunidade.html'
    cover = '<div class="frame" style="height:540px">[Insira a foto autorizada do imóvel]</div>'
    deck(s, 'Apresentação do imóvel', 'Imobiliária · Modelo', cover, [
        ('Informações do imóvel', field('Tipo de imóvel'), f'<ul class="list"><li>{field("Venda ou aluguel")} · {field("Bairro e município/UF autorizados")}</li><li>{field("Preço e condições")}</li><li>{field("Área")} m² · {field("Quartos")} quartos · {field("Banheiros")} banheiros · {field("Vagas")} vagas</li><li>{field("Características principais")}</li></ul>'),
        ('Atendimento', 'Solicite informações', f'<ul class="list"><li>Referência &nbsp; {field("Código do imóvel")}</li><li>Contato &nbsp; {field("Canal autorizado")}</li><li>{field("Identificação profissional aplicável")}</li><li>{field("Condições de visita conferidas")}</li></ul>'),
    ], 'Modelo demonstrativo')


def social_preview():
    src = '17-mockups-e-previas/recortes-redes.html'
    profile = figure(src, '11-redes-sociais/instagram/foto-de-perfil-1024.png', 'Avatar da SOS')
    cover = figure(src, '11-redes-sociais/facebook/capa-pagina-851x315.jpg', 'Capa da Página')
    story = figure(src, '11-redes-sociais/whatsapp/status-reformas.png', 'Status de reforma')
    listing = figure(src, '07-imobiliaria/venda/imovel-a-venda-feed.png', 'Modelo imobiliário')
    write(src, f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>SOS Imóveis | Simulação de recortes</title>
<link rel="stylesheet" href="{ref(src, '05-tipografia/web/fontes.css')}"><style>
*{{box-sizing:border-box}}body{{margin:0;padding:40px;background:#f6f1e9;font-family:"Instrument Sans",Arial,sans-serif;color:#211f1e}}
h1{{font-size:48px;line-height:1;letter-spacing:-.04em;margin:0 0 10px}}h2{{font-size:19px;margin:0 0 10px}}
p{{font-size:14px;line-height:1.45;margin:10px 0 0}}.grid{{display:grid;grid-template-columns:1.8fr 1fr 1fr;gap:13px;margin-top:22px}}
article{{background:white;padding:16px}}img{{display:block;width:100%;height:auto}}.sample{{position:relative;overflow:hidden}}
.desktop{{aspect-ratio:16/9}}.mobile{{aspect-ratio:2.4}}.desktop>img,.mobile>img{{height:100%;object-fit:cover}}
.avatar{{position:absolute;bottom:0;left:3%;width:22%;height:auto;aspect-ratio:1;border-radius:50%;border:3px solid white;overflow:hidden}}
.story{{aspect-ratio:9/16}}.story .mask{{position:absolute;inset:14% 6% 35%;border:2px dashed #fff;box-shadow:0 0 0 120px #211f1e48;pointer-events:none}}
.post{{aspect-ratio:3/4}}.post img{{height:100%;object-fit:cover}}.profile{{width:80px;height:80px;border-radius:50%;overflow:hidden;margin-top:12px}}
</style></head><body><h1>Recortes de redes sociais</h1><p>Provas ilustrativas. A posição do avatar e dos controles varia no aplicativo.</p>
<div class="grid"><article><h2>Facebook Página</h2><div class="sample desktop">{cover}<div class="avatar">{profile}</div></div>
<p>Enquadramento desktop de referência</p><div class="sample mobile" style="margin-top:12px">{cover}<div class="avatar">{profile}</div></div><p>Enquadramento móvel de referência</p></article>
<article><h2>Status e Stories</h2><div class="sample story">{story}<span class="mask"></span></div><p>Área conservadora de texto no quadro 9:16.</p></article>
<article><h2>Feed e perfil</h2><div class="sample post">{listing}</div><p>Simulação de miniatura 3:4 para peça 4:5.</p><div class="profile">{profile}</div><p>Recorte circular do perfil.</p></article></div></body></html>''')
    queue(src, '17-mockups-e-previas/recortes-redes.png', 1300, 840)


if __name__ == '__main__':
    website()
    decks()
    social_preview()
    email = '09-papelaria/assinatura-email.html'
    queue(email, '09-papelaria/assinatura-email-previa.png', 650, 175)
    write('scripts/html-base.json', json.dumps(HTML_JOBS, ensure_ascii=False, indent=2) + '\n')
    write('scripts/html.json', json.dumps(HTML_JOBS, ensure_ascii=False, indent=2) + '\n')
    print(f'{len(HTML_JOBS)} provas HTML preparadas.')


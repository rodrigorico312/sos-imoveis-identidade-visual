"""Modelos Word operacionais com dados e tabelas editáveis."""

from pathlib import Path

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Mm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
LOGO = ROOT / '19-exportacoes/png/sos-horizontal-positiva-1024.png'
GRAFITE, TELHA, CAL, AREIA, CINZA = '211F1E', 'A42537', 'F6F1E9', 'E6DBCE', '57504A'
SERVICE = '08-reformas-e-manutencao/'


def rgb(code):
    return RGBColor.from_string(code)


def paint(cell, hex_color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shading = OxmlElement('w:shd')
    shading.set(qn('w:fill'), hex_color)
    tc_pr.append(shading)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def run(p, text, size, color=GRAFITE, bold=False):
    r = p.add_run(text)
    r.font.name = 'Arial'
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = rgb(color)
    return r


def hr(p, color=AREIA, side='bottom'):
    borders = OxmlElement('w:pBdr')
    edge = OxmlElement('w:' + side)
    for key, value in {'val': 'single', 'sz': '9', 'space': '7', 'color': color}.items():
        edge.set(qn('w:' + key), value)
    borders.append(edge)
    p._p.get_or_add_pPr().append(borders)


def number_field(p):
    field = OxmlElement('w:fldSimple')
    field.set(qn('w:instr'), 'PAGE')
    p._p.append(field)


def header(doc):
    p = doc.sections[0].header.paragraphs[0]
    p.style = doc.styles['Normal']
    p.paragraph_format.space_after = Pt(9)
    p.add_run().add_picture(str(LOGO), width=Mm(45))
    p.add_run('\t')
    p.paragraph_format.tab_stops.add_tab_stop(Mm(170), WD_TAB_ALIGNMENT.RIGHT)
    run(p, 'BARCARENA / PA', 8, CINZA, True)
    hr(p, TELHA)


def footer(doc):
    p = doc.sections[0].footer.paragraphs[0]
    p.style = doc.styles['Normal']
    hr(p, AREIA, 'top')
    p.paragraph_format.tab_stops.add_tab_stop(Mm(170), WD_TAB_ALIGNMENT.RIGHT)
    run(p, 'SOS IMÓVEIS    /    ' + '[CONTATO AUTORIZADO]', 7.5, CINZA, True)
    p.add_run('\t')
    number_field(p)


def setup(title, category, intro=''):
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Mm(210), Mm(297)
    section.top_margin, section.bottom_margin = Mm(33), Mm(22)
    section.left_margin, section.right_margin = Mm(20), Mm(20)
    section.header_distance, section.footer_distance = Mm(14), Mm(12)
    for stylename, weight, color, size in (('Normal', False, GRAFITE, 10.5), ('Heading 1', True, GRAFITE, 14), ('Title', True, GRAFITE, 28)):
        st = doc.styles[stylename]
        st.font.name, st.font.bold, st.font.size, st.font.color.rgb = 'Arial', weight, Pt(size), rgb(color)
        st.paragraph_format.space_after = Pt(6)
        st.paragraph_format.line_spacing = 1.11
    doc.styles['Heading 1'].paragraph_format.space_before = Pt(12)
    doc.styles['Heading 1'].paragraph_format.keep_with_next = True
    for border in doc.styles['Title'].element.xpath('./w:pPr/w:pBdr/w:bottom'):
        border.set(qn('w:val'), 'nil')
    doc.core_properties.author = 'SOS Imóveis'
    doc.core_properties.title = title
    doc.core_properties.subject = 'Modelo editável'
    header(doc)
    footer(doc)
    p = doc.add_paragraph()
    run(p, category.upper(), 8.5, TELHA, True)
    p.paragraph_format.space_after = Pt(8)
    doc.add_paragraph(title, 'Title')
    if intro:
        p = doc.add_paragraph()
        run(p, intro, 10.5, CINZA)
    return doc


def fields(doc, items):
    pairs = [items[i:i + 2] for i in range(0, len(items), 2)]
    tbl = doc.add_table(rows=len(pairs), cols=2)
    tbl.autofit = False
    for col in tbl.columns:
        col.width = Mm(85)
    for row, group in zip(tbl.rows, pairs):
        no_split(row)
        for i, (label, example) in enumerate(group):
            cell = row.cells[i]
            cell.width = Mm(85)
            paint(cell, CAL)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(5)
            p.paragraph_format.space_after = Pt(6)
            run(p, label.upper() + '\n', 7.5, TELHA, True)
            run(p, example, 10)


def no_split(row, repeat=False):
    prop = row._tr.get_or_add_trPr()
    prop.append(OxmlElement('w:cantSplit'))
    if repeat:
        prop.append(OxmlElement('w:tblHeader'))


def table(doc, columns, rows, widths=None):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(columns))
    tbl.autofit = False
    widths = widths or [170 / len(columns)] * len(columns)
    for col, width in zip(tbl.columns, widths):
        col.width = Mm(width)
    for i, (row, values) in enumerate(zip(tbl.rows, [columns] + rows)):
        no_split(row, repeat=i == 0)
        for j, (cell, value) in enumerate(zip(row.cells, values)):
            cell.width = Mm(widths[j])
            paint(cell, GRAFITE if i == 0 else CAL if i % 2 else 'EEE7DF')
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(5)
            p.paragraph_format.space_after = Pt(5)
            run(p, value, 9, 'FFFFFF' if i == 0 else GRAFITE, i == 0)
    return tbl


def section(doc, title, copy):
    doc.add_heading(title, level=1)
    return doc.add_paragraph(copy)


def signature(doc, left, right=None):
    p = doc.add_paragraph()
    rule = '________________________________'
    p.paragraph_format.space_before = Pt(25)
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.tab_stops.add_tab_stop(Mm(88))
    run(p, rule + (f'\t{rule}' if right else ''), 9, CINZA)
    p = doc.add_paragraph()
    p.paragraph_format.tab_stops.add_tab_stop(Mm(88))
    run(p, left + (f'\t{right}' if right else ''), 9, CINZA)


def save(doc, rel):
    f = ROOT / (rel + '.docx')
    f.parent.mkdir(parents=True, exist_ok=True)
    doc.save(f)


def quote(name, title, category, scope, materials):
    doc = setup(title, category, 'Preencha os campos antes de apresentar as condições ao cliente.')
    fields(doc, [('Cliente', '[Nome / empresa]'), ('Data e referência', '[Data] · [Nº do orçamento]'),
                 ('Imóvel', '[Local da execução]'), ('Contato do cliente', '[Contato autorizado]')])
    section(doc, 'Escopo', scope)
    doc.add_heading('Itens e valores', level=1)
    table(doc, ['Descrição', 'Qtd. / un.', 'Valor unit.', 'Subtotal'],
          [[materials, '[Qtd.]', '[R$]', '[R$]'], ['[Mão de obra / etapa]', '[Qtd.]', '[R$]', '[R$]'],
           ['Total previsto', '', '', '[R$]']], [79, 29, 30, 32])
    section(doc, 'Materiais e exclusões', '[Quem fornece cada material] · [O que fica fora do escopo].')
    section(doc, 'Prazo e condições', '[Início a combinar] · [Duração prevista] · [Validade] · [Pagamento].')
    section(doc, 'Aceite', '[Nome do cliente] · [Data do aceite].')
    signature(doc, 'Cliente', 'Responsável SOS Imóveis')
    save(doc, SERVICE + 'orcamentos/' + name)


def proposal():
    doc = setup('Proposta comercial', 'Reformas e manutenção', '[Nome do cliente] · [Data] · [Referência da proposta]')
    fields(doc, [('Cliente', '[Nome / empresa]'), ('Contato', '[Contato autorizado]'),
                 ('Local do serviço', '[Endereço autorizado]'), ('Responsável pela proposta', '[Nome e função]')])
    section(doc, 'Objetivo do serviço', '[Descreva a necessidade informada pelo cliente e o resultado esperado para este escopo.]')
    doc.add_heading('Etapas previstas', level=1)
    table(doc, ['Etapa', 'Serviço e materiais', 'Prazo de referência'],
          [['[Etapa 1]', '[Escopo, medidas, materiais e entregas]', '[Prazo]'],
           ['[Etapa 2]', '[Escopo, medidas, materiais e entregas]', '[Prazo]']], [32, 104, 34])
    section(doc, 'Investimento e condições', '[Valor global e condições de pagamento] · [Validade] · [Condição de início]')
    section(doc, 'Responsabilidades e exclusões', '[Itens a cargo de cada parte] · [Serviços excluídos] · [Como formalizar alterações]')
    signature(doc, 'Aceite do cliente e data', 'Responsável SOS Imóveis')
    save(doc, SERVICE + 'propostas/proposta-comercial')


def order():
    doc = setup('Ordem de serviço', 'Reformas e manutenção', 'Use esta ficha para registrar a execução do escopo autorizado.')
    fields(doc, [('Ordem', '[Nº OS]'), ('Solicitação / orçamento', '[Nº de referência]'),
                 ('Cliente', '[Nome / empresa]'), ('Imóvel', '[Local autorizado]'),
                 ('Data e horário', '[Início / conclusão previstos]'), ('Responsável', '[Nome / função]')])
    doc.add_heading('Execução autorizada', level=1)
    table(doc, ['Serviço', 'Local no imóvel', 'Status'],
          [['[Descrição e material]', '[Ambiente]', '[Pendente / feito]'],
           ['[Descrição e material]', '[Ambiente]', '[Pendente / feito]']], [77, 52, 41])
    section(doc, 'Materiais, acesso e exclusões', '[Materiais previstos] · [Condição de acesso] · [Limites do serviço]')
    section(doc, 'Ocorrências e conclusão', '[Mudanças aprovadas] · [Ocorrências] · [Horário efetivo] · [Próximo passo]')
    signature(doc, 'Recebimento e data', 'Responsável SOS Imóveis')
    save(doc, SERVICE + 'ordens-de-servico/ordem-de-servico')


def report(with_photos=False):
    title = 'Relatório fotográfico' if with_photos else 'Relatório de execução'
    doc = setup(title, 'Reformas e manutenção', 'Registre condições observadas e etapas executadas com a respectiva data.')
    fields(doc, [('Cliente', '[Nome / empresa]'), ('Data e OS', '[Data] · [Nº OS]'),
                 ('Imóvel', '[Local autorizado]'), ('Responsável', '[Nome / função]')])
    if with_photos:
        for j, label in enumerate(('Condição inicial', 'Intervenção ou condição final'), 1):
            doc.add_heading(label, level=1)
            tbl = doc.add_table(rows=1, cols=1)
            tbl.autofit = False
            tbl.columns[0].width = Mm(170)
            row = tbl.rows[0]
            row.height = Mm(39)
            no_split(row)
            cell = row.cells[0]
            paint(cell, CAL)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run(p, f'[Insira a fotografia {j} autorizada]', 10, CINZA)
            p = doc.add_paragraph(f'[Foto {j}] · [Data] · [Ambiente] · [Descrição do que a imagem mostra]')
            p.paragraph_format.space_after = Pt(0)
        section(doc, 'Observações', '[Explique o vínculo entre as imagens e a ordem de serviço.]')
    else:
        doc.add_heading('Serviços executados', level=1)
        table(doc, ['Data', 'Atividade', 'Verificação / observação'],
              [['[Data]', '[Descrição e materiais empregados]', '[Condição registrada]'],
               ['[Data]', '[Descrição e materiais empregados]', '[Condição registrada]']], [24, 75, 71])
        section(doc, 'Ocorrências e alterações', '[Registro de desvios, responsável e eventual autorização.]')
        section(doc, 'Serviços pendentes', '[Atividade, motivo e prazo a confirmar, quando houver.]')
        section(doc, 'Registro de entrega', '[Data] · [Recebimento] · [Referências das fotos ou anexos].')
    save(doc, SERVICE + 'relatorios/' + ('relatorio-fotografico' if with_photos else 'relatorio-de-execucao'))


def property_sheet():
    doc = setup('Ficha de imóvel', 'Imobiliária', 'Modelo demonstrativo. Preencha com dados conferidos e fotos autorizadas.')
    fields(doc, [('Negociação', '[Venda / aluguel]'), ('Referência', '[Código]'),
                 ('Tipo de imóvel', '[Tipo]'), ('Localização autorizada', '[Bairro · município/UF]'),
                 ('Preço e unidade', '[R$ · forma/período]'), ('Condições', '[Condições confirmadas]')])
    doc.add_heading('Características', level=1)
    table(doc, ['Área', 'Quartos', 'Banheiros', 'Vagas'], [['[Área] m²', '[Qtd.]', '[Qtd.]', '[Qtd.]']])
    section(doc, 'Sobre o imóvel', '[Descrição objetiva dos ambientes, características e pontos relevantes.]')
    doc.add_heading('Fotografia', level=1)
    tbl = doc.add_table(rows=1, cols=1)
    row = tbl.rows[0]
    row.height = Mm(59)
    paint(row.cells[0], CAL)
    p = row.cells[0].paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run(p, '[Insira uma foto autorizada do imóvel]', 10, CINZA)
    section(doc, 'Atendimento', '[Contato autorizado] · [Identificação profissional aplicável] · [Data da conferência]')
    save(doc, '07-imobiliaria/fichas-de-imoveis/ficha-de-imovel')


def correspondence():
    doc = setup('Papel timbrado', 'Correspondência')
    doc.add_paragraph('[Município], [data].')
    doc.add_paragraph('[Destinatário]\n[Endereço, se aplicável]')
    doc.add_heading('[Assunto]', level=1)
    doc.add_paragraph('[Saudação]')
    doc.add_paragraph('[Redija o conteúdo da correspondência.]')
    doc.add_paragraph('Atenciosamente,')
    signature(doc, '[Nome e função]')
    save(doc, '09-papelaria/papel-timbrado-a4')
    doc = setup('Comunicado', 'Correspondência', '[Assunto] · [Data]')
    fields(doc, [('Destinatário', '[Público do comunicado]'), ('Emissor', '[Responsável / setor]')])
    section(doc, 'Informação', '[Explique o que ocorreu, o período e quem precisa saber.]')
    section(doc, 'Próximo passo', '[Diga o que o leitor pode fazer e como falar com a SOS.]')
    signature(doc, '[Nome e função]')
    save(doc, '09-papelaria/comunicado')


if __name__ == '__main__':
    quote('orcamento-de-reforma', 'Orçamento de reforma', 'Reformas',
          '[Ambientes e medidas] · [Pintura, acabamento ou adequação prevista] · [Critério de conclusão].', '[Material / acabamento]')
    quote('orcamento-de-manutencao', 'Orçamento de manutenção', 'Manutenção',
          '[Problema identificado] · [Item e local] · [Serviço de manutenção ou reparo previsto].', '[Peça / insumo]')
    proposal()
    order()
    report()
    report(True)
    property_sheet()
    correspondence()
    print('9 modelos Word gerados.')


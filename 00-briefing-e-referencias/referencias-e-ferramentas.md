# Pesquisa, procedência e ferramentas

Consulta de 10/12/2026. Os arquivos históricos permanecem na pasta original da empresa. As cópias desta pasta servem para a comparação visual.

## Materiais da SOS

| Fonte local, a partir da raiz da empresa | Uso |
| --- | --- |
| `DOCUMENTACAO_OPERACIONAL/COMECE_AQUI.md` | Escopo documental, cadastro e estágio da alteração. |
| `DOCUMENTACAO_OPERACIONAL/dados/cadastro_empresa.json` | Razão social e município. |
| `DOCUMENTACAO_OPERACIONAL/dados/servicos.json` | Descrições, condições e alcance documental dos serviços. |
| `DOCUMENTACAO_OPERACIONAL/CNAES_ATUAIS_E_PROPOSTOS.md` | Confronto entre as atividades documentais e as propostas de inclusão. |
| `projeto-lucro-clientes-sos-imoveis/assets/brand/README.md` e `source/` | Logotipo original, versão digital transparente, símbolo compacto e paleta histórica. |
| Briefing colado por Rodrigo | Venda e aluguel confirmados como atuação atual. Autorização para refazer a marca e desenvolver as peças locais. |

## Referências de identidade e aplicação

| Projeto | Observação aplicada à SOS |
| --- | --- |
| The Modern House | Organiza marca e imagem em canais editoriais distintos. Para os modelos da SOS, a foto ocupa a maior área útil e a negociação recebe um título próprio. [Lena Winkler Creative Office](https://www.lenawinkler.co/work/the-modern-house) |
| DART Property & Construction | O estudo mostra a aplicação do desenho ao lado da carroceria e em comunicação comercial. Na SOS, a composição veicular foi pensada em blocos de marca, frente e contato. [Tann Westlake](https://www.tannwestlake.com/work/dart/) |
| Aspect Maintenance | O caso combina frota, uniforme, sinalização, papelaria técnica e interface responsiva. A SOS adota um mesmo símbolo e uma assinatura coerente nesses pontos de contato. [See Think Do](https://seethinkdo.co.uk/work/aspect/) |
| Strickland Estate Agents | O manual documenta hierarquia de placas e posição dos elementos. As placas da SOS priorizam o tipo de negócio, seguido do canal de contato. [Manual da Strickland](https://realestate.digitalcentral.com.au/assets/styleguides/BrandGuidelines-StricklandEstateAgents-Small.pdf) |

A referência de construção, os desenhos, as paletas e os modelos da SOS foram feitos para este projeto. As imagens de ambientes e mãos em situação de trabalho foram geradas com ImageGen para ilustrar o sistema. Consulte `prompts-de-imagens.json` para o registro exato.

## Especificações digitais

| Canal | Formato escolhido | Fonte e condição |
| --- | --- | --- |
| Instagram feed | 1080 × 1350 px, 4:5 | Formato de trabalho para posts e sequência. A página oficial de fotos retornou acesso restrito na consulta pública. O Ads Guide confirma 4:5 como referência de feed em seu contexto publicitário. Confira a prévia do feed orgânico na conta. [Ajuda do Instagram](https://help.instagram.com/1631821640426723) · [Meta Ads Guide](https://business-auth.facebook.com/business/ads-guide/update/video/instagram-feed/outcome-sales/pixel) |
| Instagram Stories | 1080 × 1920 px, 9:16 | Formato orgânico do kit. A faixa de 14% no topo, 35% no rodapé e 6% nas laterais foi usada como área conservadora para texto, com base no guia de anúncios. Resolução publicitária recomendada no guia de imagem consultado é 1440 × 2560 px. [Meta Ads Guide](https://business-auth.facebook.com/business/ads-guide/update/image/instagram-story) |
| Capas de vídeo | 1080 × 1920 px, 9:16 | Texto principal concentrado no centro para conferir recortes verticais na grade e no player. Posição de interface deve ser verificada na conta. [Meta Ads Guide para Reels](https://business-auth.facebook.com/business/ads-guide/update/image/instagram-reels?locale=en_GB) |
| Facebook Página | JPG de 851 × 315 px e avatar quadrado | Medida de trabalho e cenários 16:9 e 2,4:1 a partir da referência da Ajuda. A consulta direta da página de medidas retornou acesso restrito. As provas representam os recortes e o avatar sobreposto, sujeitos à conta e ao dispositivo. [Ajuda do Facebook](https://www.facebook.com/help/125379114252045) · [Referência que remete à Ajuda](https://www.owox.com/blog/articles/all-facebook-photo-sizes) |
| WhatsApp Business | Perfil quadrado e Status vertical | A Ajuda oficial confirma fotografia em Status. O formato 9:16 e o perfil 512 × 512 px são escolhas do kit. A Ajuda acessada não fixa dimensões por conta. [Ajuda do WhatsApp](https://faq.whatsapp.com/643144237275579/) · [WhatsApp Status](https://www.whatsapp.com/status) |

## Ferramentas avaliadas

| Ferramenta | Aplicação, dependência e licença | Decisão |
| --- | --- | --- |
| Inkscape | Editor local de SVG, edição de nós, importação e exportação gráfica. GPL. | Indicado para editar os arquivos. O mestre foi construído por curvas e exportado pelo script do projeto. [Inkscape](https://inkscape.org/) |
| Potrace e VTracer | Vetorização automática de raster. Potrace usa GPL e VTracer usa licença MIT. | Avaliados como caminhos de rastreamento. A solução nova usa desenho geométrico original e glifos convertidos em contorno. [Potrace](https://potrace.sourceforge.net/) · [VTracer](https://github.com/visioncortex/vtracer) |
| SVGO | Otimização de SVG por Node.js, licença MIT. | Avaliado para compactação. A exportação já simplifica coordenadas e mantém identificadores do arquivo mestre. [SVGO](https://github.com/svg/svgo) |
| FontTools | Manipulação de glifos, eixos e contornos. Licença MIT. | Utilizado para instanciar a Instrument Sans e gerar contornos editáveis. [Documentação](https://fonttools.readthedocs.io/en/latest/) |
| CairoSVG | Conversor SVG com runtime Cairo e dependências Python. LGPL. | Avaliado para exportação. O processo usa ReportLab nos vetores e Chromium nas composições. [Documentação](https://cairosvg.org/documentation/) |
| Typst | Diagramação e PDF com compilador próprio. Apache-2.0. | Avaliado. O manual usa HTML/CSS editável, com o mesmo fonte para tela e impressão. [Repositório](https://github.com/typst/typst) |
| ReportLab e PyMuPDF | PDF vetorial por caminhos, renderização e abertura de provas. BSD para ReportLab. PyMuPDF tem licenciamento AGPL/comercial. | Uso local na geração, inspeção e exportação. Os binários dessas bibliotecas ficam no runtime. [ReportLab](https://docs.reportlab.com/) · [PyMuPDF](https://pypi.org/project/PyMuPDF/) |
| Edge instalado, Playwright Core, Pillow | Renderização, PDFs de composição e codificação PNG, JPEG, WebP e ICO. Playwright é Apache-2.0. Pillow usa licença HPND. | Uso local em renderizador isolado, com recursos da pasta e sem publicação. [Playwright](https://playwright.dev/docs/api/class-page) · [Pillow](https://pillow.readthedocs.io/) |
| python-docx e Microsoft Word instalado | Estrutura nativa OOXML e prova PDF pelo renderizador do Word. | Edição de texto e tabelas no DOCX e prova local. [python-docx](https://python-docx.readthedocs.io/) |
| W3C WCAG | Fórmula de luminância relativa e contraste. | Utilizada para conferir a paleta em sRGB. [WCAG 1.4.3](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html) |

Os scripts e o relatório de qualidade descrevem o uso efetivo e os limites de reprodução.


# Relatório de qualidade | SOS Imóveis 1.0

Conferência local em 10/12/2026. A identidade visual e os modelos permanecem como proposta para revisão da SOS.

## Desenho e versões

- **Marca-mestre e derivados.** 25 SVGs de marca passaram na leitura XML e na validação dos elementos internos. Os contornos vetoriais estão fechados. A conferência procurou texto dependente de fonte, imagem raster embutida, IDs repetidos e arquivos vazios. Os 23 PDFs de marca têm comandos de desenho e zero imagem raster.
- **Construção e leitura.** Conferi a área de proteção, a proporção das assinaturas e a construção sobre o gabarito. Revisei as versões clara, escura e preta, a marca-d’água e as reduções por comparação nas páginas 9 a 15 e 20 a 21. A família de símbolos foi observada de 16 a 64 px e a legibilidade em impressão permanece condicionada à prova física.
- **Exportações.** 125 arquivos raster foram abertos. Conferi a largura das exportações PNG de marca, a presença de alfa e as três resoluções do ICO, 16, 32 e 48 px. Tamanhos maiores são medidos pela largura da imagem. Avatar e favicon usam tela quadrada.

## Cores e tipografia

- **Contraste sRGB.** 14,60:1 para Grafite em Cal, 6,44:1 para Telha em Cal, 7,25:1 para Branco em Telha, 16,41:1 para Branco em Grafite, 7,04:1 para Cinza em Cal e 5,31:1 para Telha em Areia. Telha em Grafite fica em 2,27:1, por isso a aplicação escura usa a assinatura branca. [Método WCAG](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html)
- **Tipografia.** Conferência da tabela de caracteres da Instrument Sans, carregamento do WOFF2 e amostras no PDF. A pilha de fontes de sistema renderiza ², e “m²” foi conferido no PDF. A Arial foi usada nos documentos Word. A distribuição das fontes acompanha licença e SHA-256.
- **Impressão.** O kit registra sRGB. A prova de cor e a conversão CMYK dependem do perfil ICC do fornecedor e do substrato.

## Aplicações e editáveis

- **Artes.** Renderizei 47 artes, entre arquivos digitais, artes-base físicas e simulações. Conferi dimensões finais, limites de texto e recortes. Os 16 PDFs físicos passaram na conferência da escala nominal, com tolerância de 0,35 mm, e não contêm imagens raster. As artes de tinta branca foram conferidas em contraste escuro.
- **Redes.** A capa Facebook foi exportada em JPG de 851 × 315 px, com 20.805 bytes. A prova visual mostra dois enquadramentos para Página, recorte circular do avatar, miniatura de feed e margem de segurança 9:16. As especificações diretamente acessíveis e as páginas restritas estão registradas em [referências e ferramentas](../00-briefing-e-referencias/referencias-e-ferramentas.md). A aparência de cada conta deve ser conferida no momento da aplicação.
- **Documentos.** Os nove DOCX foram abertos em instância separada do Microsoft Word, exportados para PDF e renderizados. Cada modelo tem uma página na prova original. Revisei tabelas, textos, cabeçalho, rodapé, campos, fotografias e áreas de aceite.
- **Apresentações.** As três apresentações somam 12 páginas PDF. A conferência visual foi complementada por edição de um campo em cada HTML e abertura do conteúdo da cópia baixada localmente. Os modelos originais permanecem livres dos dados de teste.
- **Site.** A referência offline abriu em 1440 e 390 px. As cinco âncoras apontaram para as seções corretas nos dois tamanhos. A simulação de formulário tem rótulos e estado de demonstração. O kit registra recursos e composição visual para adoção futura.

## Manual, catálogo e empacotamento

- Renderizei as 30 páginas do manual e revisei as páginas individualmente em folhas de contato, com inspeção ampliada das aplicações que exigiram ajuste. Os controles verificaram número de páginas, rodapés, links do sumário, recursos locais, largura e conteúdo próximo ao rodapé.
- O pacote passou na leitura automatizada de 100 SVGs, 53 PDFs e nove HTMLs. Nenhum arquivo inválido ou recurso HTML local ausente foi apontado na conferência final.
- O empacotador reabre o ZIP, verifica o CRC, compara os nomes com o inventário CSV e confere o SHA-256 de cada entrada com o arquivo extraído correspondente. As fontes e scripts ficam no mesmo conjunto para exportação futura.
- Ferramentas utilizadas na conferência e nas exportações: Edge 158.0.4370.61, Playwright Core 1.62.1, Microsoft Word 16.0.17328.20206, FontTools 4.66.1, ReportLab 4.5.1, PyMuPDF 1.27.2.3, Pillow 12.2.0 e python-docx 1.2.0. A inspeção técnica está em [validacao-estrutural.json](validacao-estrutural.json).

## Pendências de aplicação

| Etapa | Depende de |
| --- | --- |
| Adoção criativa | Aprovação da direção A, assinatura, descritor, cores e slogan. |
| Publicação de anúncios | Fotografia do próprio imóvel, dados comerciais conferidos, contato e identificação profissional aplicável. |
| Perfis e canais | Confirmação dos contatos, identificadores e recortes na conta. |
| Produção física | Medidas reais, material, processo gráfico e prova. |
| Site e sistema | Integração e revisão no produto quando solicitadas. |


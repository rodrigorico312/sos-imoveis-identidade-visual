# Kit visual para site e sistema

A [referência de interface](referencia-interface.html) organiza **À venda**, **Para alugar**, **Reformas**, **Manutenção** e **Contato**. As capturas de [desktop](previas/desktop-1440.png) e [celular](previas/celular-390.png) mostram composição, espaçamento e hierarquia. O protótipo local tem navegação por âncoras e um formulário ilustrativo.

## Ativos

- Use `logos/sos-horizontal-positiva.svg` no cabeçalho claro. Em fundo escuro, use `sos-horizontal-negativa.svg`. Aplique `sos-simbolo-telha.svg` nas áreas compactas em que o nome já aparece.
- Use `logos/sos-favicon.svg` e `icones/favicon.ico` para aba do navegador. Os PNG 180, 192 e 512 px servem para ícones de aplicação, quando o produto definir essa integração. Inclua textos alternativos para a marca conforme o contexto.
- Hospede os WOFF2 de `fontes` junto do CSS. Carregue o `design-tokens.css`; use a Instrument Sans em peso 700 para títulos, 600 para rótulos e 400–500 para leitura. Distribua a fonte com o arquivo de licença.
- Use `social/compartilhamento-1200x630.jpg` como referência de imagem de compartilhamento. Configure o caminho público HTTPS apenas na eventual implementação.

## Composição

| Elemento | Referência |
| --- | --- |
| Conteúdo | Área útil de até 1200 px. Margem de 24 px em celular e 64 px em desktop. Grade base de 8 px. |
| Títulos | 42–77 px no início da página conforme a largura, entrelinha próxima de 1,0 e peso 700. Títulos de seção responsivos, mais baixos que o título principal. |
| Textos | 16–18 px no conteúdo principal, entrelinha de 1,5 e cor Grafite. Use Cinza em texto secundário sobre Cal. |
| Botões | Altura mínima de referência de 44 px. Cor de texto e superfície com contraste nítido. Use URL e rótulo que descrevam a ação. |
| Formulários | Rótulo persistente, campo com borda, indicação de foco visível e mensagens específicas junto ao campo. Confirme informação obrigatória somente na implementação. |
| Estado e erro | Inclua texto descritivo ou ícone acompanhado de rótulo. Confirme foco, leitura e respostas ao longo do futuro fluxo. |
| Fotografia | Preserve orientação e atributos do imóvel. Mantenha título e botão em painel com contraste constante. |
| Tema escuro | Marca negativa. Texto Branco ou Cal sobre Grafite. Evite Telha para texto sobre Grafite, combinação de 2,27:1 na paleta. |

Os parâmetros estão em `brand-tokens.json`. O kit demonstrou ancoragem e renderização offline. A adoção em produto e a publicação são etapas futuras.


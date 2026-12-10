# Reprodução local

Trabalhe em uma cópia do pacote. Os arquivos em `00-briefing-e-referencias` e `05-tipografia` são entradas da geração. A marca foi desenhada à mão em caminhos e montada a partir do dicionário de versões em `marca.py`.

1. Com Python 3.11 ou superior e FontTools, Pillow, ReportLab e PyMuPDF, execute `python marca.py` e `python artes.py`.
2. Com python-docx, execute `python documentos.py`. Para as provas Word no Windows, use `python conferir_word.py <diretorio-de-provas>` com Word e pywin32. O script exporta uma prova do DOCX em uma instância separada. Use `python preparar_provas.py <diretorio-de-provas>` para copiar os PDFs e gerar os retratos de referência do manual.
3. Execute `python kit_digital.py`, depois exporte HTML e arte com `node renderizar.mjs all <caminho-do-log>`.
4. Execute `python manual.py` e renderize os documentos editoriais com `node renderizar.mjs html <caminho-do-log>`. O HTML completo do manual é a fonte editável de publicação e pode ser impresso diretamente com o CSS incluído.
5. Use `python organizar_entrega.py` para atualizar o mapa e o ZIP após conferir as peças. Consulte o relatório de qualidade para o método de validação dos arquivos deste pacote.

O exportador usa Node, playwright-core e um Edge/Chromium instalado. Informe `SOS_PLAYWRIGHT_PATH` quando o pacote playwright-core estiver fora da resolução padrão e `SOS_BROWSER_PATH` com o caminho do executável. Use um diretório temporário específico da tarefa no processo de renderização. O gerador de recursos `preparar_referencias.py` documenta a preparação dos arquivos históricos, imagens ilustrativas e fontes. Ao reexportar os ativos do kit já completo, reaproveite as entradas incluídas.


"""Abre cada modelo em instância isolada do Word e exporta uma prova PDF."""

from pathlib import Path
import sys

import win32com.client

root = Path(__file__).resolve().parents[1]
proof = Path(sys.argv[1]).resolve()
proof.mkdir(parents=True, exist_ok=True)
word = win32com.client.DispatchEx('Word.Application')
word.Visible = False
word.DisplayAlerts = 0
word.AutomationSecurity = 3
try:
    for source in sorted(root.rglob('*.docx')):
        doc = word.Documents.Open(str(source), ReadOnly=True, AddToRecentFiles=False, Visible=False)
        try:
            dest = proof / (source.stem + '.pdf')
            doc.ExportAsFixedFormat(str(dest), 17, OpenAfterExport=False, BitmapMissingFonts=False)
            print(dest.name, flush=True)
            if not dest.exists():
                raise RuntimeError(f'Word não exportou {source.name}')
        finally:
            doc.Close(False)
finally:
    word.Quit(False)


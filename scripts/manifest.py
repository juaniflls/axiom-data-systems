#!/usr/bin/env python3
"""Verify or deliberately regenerate the release manifest (stdlib only)."""
from pathlib import Path
import hashlib, json, sys
root = Path(__file__).resolve().parents[1]
manifest = root / 'MANIFEST.sha256.json'
exclude = {'.git', '.venv', '__pycache__', '.ipynb_checkpoints', '__MACOSX'}
private = {'transcripciones_texto.csv','registro_docente.csv','casos_texto.csv','auditoria_diapos.csv','revision_visual_42.csv','inventario_fuentes.csv'}
files = {}
for p in sorted(root.rglob('*')):
    rel=p.relative_to(root)
    if any(x in exclude for x in rel.parts) or p.name=='.DS_Store' or p==manifest: continue
    if p.is_symlink(): raise SystemExit(f'Symlink not allowed: {rel}')
    if not p.is_file(): continue
    if p.name in private or p.suffix.lower() in {'.docx','.pptx','.pdf','.zip','.pem','.key'} or p.name.startswith('.env'):
        raise SystemExit(f'Unreviewed or private file: {rel}')
    files[rel.as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
if sys.argv[1:]==['--write']:
    manifest.write_text(json.dumps(files,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(f'Manifest written: {len(files)} files')
elif not sys.argv[1:]:
    expected=json.loads(manifest.read_text(encoding='utf-8'))
    if files!=expected:
        changes=sorted(k for k in files.keys()|expected.keys() if files.get(k)!=expected.get(k))
        raise SystemExit('Package changed; review before publishing:\n'+'\n'.join(changes))
    print(f'Integrity OK: {len(files)} files')
else:
    raise SystemExit('Usage: manifest.py [--write]')

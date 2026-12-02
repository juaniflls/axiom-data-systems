#!/usr/bin/env python3
from pathlib import Path
import numpy as np
import pandas as pd
import nbformat
root=Path(__file__).resolve().parents[1]; r=root/'resultados'
nb=nbformat.read(root/'Axiom_Data_Systems.ipynb',as_version=4); nbformat.validate(nb)
for c in nb.cells:
    if c.cell_type=='code':
        assert c.execution_count is not None
        assert all(o.output_type!='error' for o in c.outputs)
v=pd.read_csv(r/'validaciones.csv'); assert len(v)==48 and v.resultado.eq('APROBADA').all()
f=pd.read_csv(r/'catalogo_figuras.csv'); assert len(f)==40 and f.figura.is_unique
for col in ['png','svg']:
    assert all((root/p).is_file() and (root/p).stat().st_size>0 for p in f[col])
a=pd.read_csv(r/'comparacion_calibracion.csv'); assert np.allclose(a.IT-a.CT-a.impuesto_firma,a.beneficio)
assert np.allclose(a.CF+a.CV,a.CT)
for name,count in [('frontera_viabilidad',8181),('monte_carlo',500),('compradores_heterogeneos',1000),('firmas_heterogeneas',20)]:
    assert len(pd.read_csv(r/(name+'.csv')))==count
for p in root.rglob('*'):
    if any(x in p.parts for x in ('.git','.venv','__pycache__')): continue
    assert p.name not in {'transcripciones_texto.csv','registro_docente.csv','casos_texto.csv','auditoria_diapos.csv','revision_visual_42.csv'}, f'Private source: {p}'
    assert p.suffix.lower() not in {'.docx','.pptx','.pdf','.zip'}, f'Unreviewed document: {p}'
print(f'OK: {len(v)} internal checks, {len(f)} figures in PNG and SVG, accounting and public-file checks.')

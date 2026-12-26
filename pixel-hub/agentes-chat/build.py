"""Gera index.html a partir de fonte.html, com os Pixel Icons e as marcas que a página usa."""
import json, re, sys
from pathlib import Path
A = Path(__file__).parent; F = A.parent / 'fontes'
sys.path.insert(0, str(F / 'icones'))
from mascaras import mascarar
html = (A / 'fonte.html').read_text()
I = json.loads((F / 'icones/icons2.json').read_text())
usados = {k: mascarar(v['svg'], 'm-' + k) for k, v in I.items() if f"'{k}'" in html}
faltam = [n for n in re.findall(r"ic\('([\w-]+)'\)", html) if n not in usados and n not in ('conversa', 'tarefa', 'caixa')]
assert not faltam, f'ícones inexistentes: {faltam}'
marcas = json.JSONDecoder().raw_decode((F / 'marcas-entrevista.js').read_text().split('PX_MARCAS=', 1)[1])[0]['ferr']
marcas = {k: {'hex': v['hex'], 'path': v['path']} for k, v in marcas.items() if v.get('tipo') == 'marca' and f"'{k}'" in html}
(A / 'index.html').write_text(html.replace('__ICONES__', json.dumps(usados)).replace('__MARCAS__', json.dumps(marcas)))
print(len(usados), 'ícones;', 'marcas:', *marcas)

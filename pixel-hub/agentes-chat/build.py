"""Gera index.html a partir de fonte.html, com os Pixel Icons e as marcas que a página usa.

Com o nome do produto, que não vai para o repositório público:
  PRODUTO="Nome" python3 agentes-chat/build.py /caminho/fora/do/repo/index.html
Fotos de pessoas também não: FOTOS=/pasta/fora/do/repo com arquivos <chave>.jpg (ex.: fabi.jpg).
"""
import base64, json, os, re, sys
from pathlib import Path
A = Path(__file__).parent; F = A.parent / 'fontes'
sys.path.insert(0, str(F / 'icones'))
from mascaras import mascarar
html = (A / 'fonte.html').read_text()
I = json.loads((F / 'icones/icons2.json').read_text())
usados = {k: mascarar(v['svg'], 'm-' + k) for k, v in I.items() if f"'{k}'" in html}
faltam = [n for n in re.findall(r"ic\('([\w-]+)'\)", html) if n not in usados and n not in ('conversa', 'tarefa', 'caixa', 'sortear')]
assert not faltam, f'ícones inexistentes: {faltam}'
marcas = json.JSONDecoder().raw_decode((F / 'marcas-entrevista.js').read_text().split('PX_MARCAS=', 1)[1])[0]['ferr']
marcas = {k: {'hex': v['hex'], 'path': v['path']} for k, v in marcas.items() if v.get('tipo') == 'marca' and f"'{k}'" in html}
nome = os.environ.get('PRODUTO', '')
saida = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else A / 'index.html'
assert not nome or A.resolve().parents[1] not in saida.parents, 'com PRODUTO, gere fora do repositório: ele é público'
fotos = {p.stem: 'data:image/jpeg;base64,' + base64.b64encode(p.read_bytes()).decode() for p in Path(os.environ['FOTOS']).glob('*.jpg')} if os.environ.get('FOTOS') else {}
assert not fotos or A.resolve().parents[1] not in saida.parents, 'com FOTOS, gere fora do repositório: ele é público'
assert "'" not in nome and '<' not in nome, 'nome inválido'
html = html.replace('__FOTOS__', json.dumps(fotos)).replace('__PRODUTO__', nome).replace('__TITULO__', nome or 'Agentes chat visual Pixel')
saida.write_text(html.replace('__ICONES__', json.dumps(usados)).replace('__MARCAS__', json.dumps(marcas)))
print(len(usados), 'ícones;', 'marcas:', *marcas)

"""Falha se algum link ou arquivo interno do site não existir.

Uso: python scripts/checar_links.py [pasta]   (padrão: public)
Confere href/src relativos ou absolutos (/...) e âncoras (#id) dentro do site.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

raiz = Path(sys.argv[1] if len(sys.argv) > 1 else "public").resolve()


class Coletor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        for chave in ("href", "src"):
            if a.get(chave):
                self.links.append(a[chave])


def ler(pagina: Path) -> Coletor:
    c = Coletor()
    c.feed(pagina.read_text(encoding="utf-8"))
    return c


def destino(pagina: Path, caminho: str) -> Path:
    alvo = (raiz / caminho.lstrip("/")) if caminho.startswith("/") else (pagina.parent / caminho)
    return alvo / "index.html" if (caminho == "" or caminho.endswith("/")) else alvo


paginas = sorted(raiz.rglob("*.html"))
cache = {p: ler(p) for p in paginas}
erros = []
for pagina, c in cache.items():
    for link in c.links:
        if re.match(r"^(https?:|mailto:|data:)", link):
            continue
        caminho, _, ancora = link.partition("#")
        alvo = destino(pagina, caminho).resolve() if caminho else pagina
        rel = pagina.relative_to(raiz)
        if not alvo.exists():
            erros.append(f"{rel}: '{link}' não existe")
        elif ancora and alvo.suffix == ".html" and ancora not in (cache.get(alvo) or ler(alvo)).ids:
            erros.append(f"{rel}: âncora '#{ancora}' não existe em {alvo.relative_to(raiz)}")

print(f"{len(paginas)} páginas verificadas")
if erros:
    print("\n".join(erros))
    sys.exit(1)
print("nenhum link quebrado")

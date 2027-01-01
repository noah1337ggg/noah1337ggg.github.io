#!/usr/bin/env python3
"""Gera docs/ a partir de content/ e src/. Sem dependências: python3 build.py"""
import html, re, shutil
from pathlib import Path

R = Path(__file__).resolve().parent
C, S, O = R / "content", R / "src", R / "docs"
NAV = ["Journal", "Now", "Projects", "Collections", "Tribuna"]

def inline(t, r):
    t = html.escape(t)
    t = re.sub(r"!\[(.*?)\]\((.*?)\)", lambda m: f'<img src="{r}{m[2]}" alt="{m[1]}" loading="lazy">', t)
    t = re.sub(r"\[(.*?)\]\((.*?)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)

def md(text, r):
    out, par, ul = [], [], False
    for line in text.split("\n") + [""]:
        item, head = line.startswith("- "), line.startswith("## ")
        if par and (item or head or not line.strip()):
            out.append(f"<p>{inline(' '.join(par), r)}</p>"); par.clear()
        if ul and not item:
            out.append("</ul>"); ul = False
        if item:
            if not ul: out.append("<ul>"); ul = True
            out.append(f"<li>{inline(line[2:], r)}</li>")
        elif head: out.append(f"<h2>{inline(line[3:], r)}</h2>")
        elif line.strip(): par.append(line.strip())
    return "".join(out)

def load(f):
    text, meta = f.read_text("utf-8"), {}
    if text.startswith("---"):
        _, front, text = text.split("---", 2)
        meta = {k.strip(): html.escape(v.strip()) for k, v in (l.split(":", 1) for l in front.strip().split("\n") if ":" in l)}
    return {"titulo": f.stem, **meta, "slug": f.stem, "body": text.strip()}

def coll(name):
    return [load(f) for f in sorted((C / name).glob("*.md"))]

def page(path, title, main, cls=""):
    r = "../" * path.count("/")
    nav = "".join(f'<a href="{r}{n.lower()}/index.html"{" aria-current=page" if path.startswith(n.lower()+"/") else ""}>{n}</a>' for n in NAV)
    out = O / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="{title}. Website pessoal e editorial de Noah.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono&family=Inter+Tight:wght@400;600;700&family=Instrument+Serif:ital@0;1&display=swap">
<link rel="stylesheet" href="{r}assets/style.css"><script src="{r}assets/main.js" defer></script></head>
<body class="{cls}"><a class="skip m" href="#conteudo">Pular para o conteúdo</a><div id="bar" aria-hidden="true"></div>
<header class="head grid m"><a class="brand" href="{r}index.html">Noah</a><nav aria-label="Principal">{nav}</nav><time id="clock" aria-label="Hora local"></time></header>
<main id="conteudo">{main}</main></body></html>""", "utf-8")

def title(t, sub=""):
    return f'<div class="grid ptitle"><h1>{t}</h1><p class="m">{sub}</p><div class="rule"></div></div>'

shutil.rmtree(O, ignore_errors=True)
shutil.copytree(S / "assets", O / "assets")
if (R / "images").exists(): shutil.copytree(R / "images", O / "images")
(O / ".nojekyll").touch()
page("index.html", "Noah", (S / "home.html").read_text("utf-8"), "home")

# Journal: mais recente primeiro
posts = sorted(coll("journal"), key=lambda p: p.get("data", ""), reverse=True)
rows = "".join(f'<li><a class="grid row" href="{p["slug"]}/index.html"><span class="m">{p.get("data","")}</span><b>{p["titulo"]}</b><span class="m">{p.get("categoria","")}</span></a></li>' for p in posts)
page("journal/index.html", "Journal, Noah", title("Journal", "Textos, ensaios e anotações") + f'<ul class="list">{rows}</ul>')
for i, p in enumerate(posts):
    pn = "".join(f'<a href="../{q["slug"]}/index.html">{label}: {q["titulo"]}</a>' for label, j in (("Mais recente", i-1), ("Anterior", i+1)) if 0 <= j < len(posts) for q in [posts[j]])
    page(f'journal/{p["slug"]}/index.html', f'{p["titulo"]}, Noah', f'<article class="grid read"><p class="m">{p.get("data","")} {p.get("categoria","")}</p><h1>{p["titulo"]}</h1><div class="text drop">{md(p["body"], "../../")}</div><div class="after m"><button id="copy">Copiar link</button>{pn}</div></article>')

# Now
now = load(C / "now.md")
blocks = "".join(f'<section class="grid now"><h2>{html.escape(h)}</h2><div class="text">{md(b, "../")}</div></section>' for h, _, b in (s.partition("\n") for s in re.split(r"^## ", now["body"], flags=re.M)[1:]))
page("now/index.html", "Now, Noah", title("Now", f'Atualizado em {now.get("data","")}') + blocks)

# Projects
projs = coll("projects")
items = "".join(f'<li class="grid proj"><a href="{p["slug"]}/index.html"><b>{p["titulo"]}</b><span class="text">{p.get("descricao","")}</span><span class="m">{p.get("estado","")}, {p.get("periodo","")}</span></a></li>' for p in projs)
page("projects/index.html", "Projects, Noah", title("Projects", "Projetos, experimentos e trabalhos") + f'<ul class="list">{items}</ul>')
for p in projs:
    page(f'projects/{p["slug"]}/index.html', f'{p["titulo"]}, Noah', title(p["titulo"], p.get("descricao","")) + f'<div class="grid read"><dl class="side m"><dt>Estado</dt><dd>{p.get("estado","")}</dd><dt>Período</dt><dd>{p.get("periodo","")}</dd></dl><div class="text">{md(p["body"], "../../")}</div></div>')

# Collections
sets = coll("collections")
cells = "".join(f'<li><a href="{c["slug"]}/index.html"><b>{c["titulo"]}</b><span class="m">{len(re.findall(r"^- ", c["body"], re.M))} itens</span></a></li>' for c in sets)
page("collections/index.html", "Collections, Noah", title("Collections", "Conjuntos que crescem separadamente") + f'<ul class="cells">{cells}</ul>')
for c in sets:
    page(f'collections/{c["slug"]}/index.html', f'{c["titulo"]}, Noah', title(c["titulo"], c.get("descricao","")) + f'<div class="grid read"><div class="text cat">{md(c["body"], "../../")}</div></div>')

# Tribuna
eds = sorted(coll("tribuna"), key=lambda e: e["slug"], reverse=True)
mast = '<div class="grid"><p class="mast">Tribuna</p></div>'
arch = "".join(f'<li><a class="grid row" href="{e["slug"]}/index.html"><span class="m">Nº {e.get("numero","")}</span><b>{e["titulo"]}</b><span class="m">{e.get("data","")}</span></a></li>' for e in eds)
page("tribuna/index.html", "Tribuna, Noah", '<h1 class="sr">Tribuna</h1>' + mast + f'<ul class="list">{arch}</ul>', "trib-page")
for e in eds:
    body = md(e["body"], "../../")
    heads = re.findall(r"<h2>(.*?)</h2>", body)
    for i, h in enumerate(heads): body = body.replace(f"<h2>{h}</h2>", f'<h2 id="m{i}">{h}</h2>', 1)
    toc = "".join(f'<li><a href="#m{i}">{h}</a></li>' for i, h in enumerate(heads))
    page(f'tribuna/{e["slug"]}/index.html', f'Tribuna nº {e.get("numero","")}, Noah', mast + f'<article class="grid read"><p class="m">Edição nº {e.get("numero","")}, {e.get("data","")}</p><h1>{e["titulo"]}</h1><nav class="side m" aria-label="Sumário">Sumário<ul>{toc}</ul>Créditos: {e.get("creditos","")}</nav><div class="text">{body}</div></article>', "trib-page")

page("404.html", "Página não encontrada, Noah", title("404", "Esta página não existe") )
# o GitHub Pages serve o 404 em qualquer profundidade
f = O / "404.html"; f.write_text(f.read_text("utf-8").replace("<head>", '<head><base href="/">'), "utf-8")
print("docs/ gerado")

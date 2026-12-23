"""Kopīgā slaidrāžu mašīna: palīgfunkcijas, izkārtojumi un HTML salikšana.

Katra prezentācija (scripts/sanoks.py, scripts/laiks.py) izsauc init(<mape>), pieraksta slaidus ar S(...)
un beigās build(...). Rezultāts ir <mape>/index.html.
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = ROOT
SIZES = {}
CREDITS = {}
SLIDES = []
e = html.escape


def init(subdir):
    global DIR, SIZES, CREDITS
    DIR = os.path.join(ROOT, subdir)
    SIZES = json.load(open(os.path.join(DIR, "img/sizes.json")))
    p = os.path.join(DIR, "data/credits.json")
    CREDITS = json.load(open(p)) if os.path.exists(p) else {}
    SLIDES.clear()


def S(kind, **kw):
    SLIDES.append((kind, kw))


def img(key, alt="", cls="", eager=False):
    w, h = SIZES[key]
    load = "eager" if eager else "lazy"
    return f'<img src="img/{key}.jpg" width="{w}" height="{h}" alt="{e(alt)}" class="{cls}" loading="{load}" decoding="async">'


def cap(text):
    return f'<p class="cap">{e(text)}</p>' if text else ""


def para(text):
    return "".join(f"<p>{e(t)}</p>" for t in text.split("\n")) if text else ""


INK, PAPER, RED, MUTED, LINE, GOLD = "#1B1A17", "#F4EFE6", "#8C2F2B", "#5F574C", "#D8CDB8", "#B8862E"


def wrap(t, n):
    words, line, lines = t.split(), "", []
    for w in words:
        if line and len(line + " " + w) > n:
            lines.append(line)
            line = w
        else:
            line = (line + " " + w).strip()
    lines.append(line)
    return lines


# ---------------------------------------------------------------- HTML

def render(i, kind, kw):
    n = i + 1
    notes = kw.get("notes", "")
    cls = " dark" if kw.get("dark") else ""
    t = kw.get("title", "")
    a = ""
    if kind == "title":
        a = f'''<div class="work">{img(kw["main"], "Puškina portrets", eager=True)}</div>
<div class="other">{img(kw["other"], "Ruslans un Ludmila", eager=True)}</div>
<h1 class="title">{e(t)}</h1><div class="context">{para(kw["text"])}<p class="by">{e(kw["by"])}</p></div>{cap(kw["credit"])}'''
    elif kind == "number":
        pic = f'<div class="pic">{img(kw["img"], "")}</div>' if kw.get("img") else ""
        if pic:
            cls += " has-pic"
        a = f'<div class="num">{e(kw["n"])}</div><div class="txt">{para(kw["text"])}</div>{pic}{cap(kw.get("credit", ""))}'
    elif kind == "portrait":
        a = f'<div class="pic">{img(kw["img"], t)}</div><div class="txt"><h2>{e(t)}</h2>{para(kw.get("text", ""))}</div>{cap(kw.get("credit", ""))}'
    elif kind == "full":
        fit = kw.get("fit", "cover")
        side = kw.get("side", "left")
        cls += f" fit-{fit}"
        body = para(kw.get("text", ""))
        txt = f'<div class="panel {side}"><h2>{e(t)}</h2>{body}</div>' if t else ""
        pos = f' style="object-position:{kw["pos"]}"' if kw.get("pos") else ""
        a = f'<div class="bleed">{img(kw["img"], t).replace("<img ", "<img" + pos + " ", 1)}</div>{txt}{cap(kw.get("credit", ""))}'
    elif kind == "word":
        sub = f'<p class="sub">{e(kw["sub"])}</p>' if kw.get("sub") else ""
        a = f'<div class="big">{para(kw["text"])}</div>{sub}'
    elif kind == "gallery":
        if kw.get("fit") == "contain":
            cls += " g-contain"
        figs = "".join(f'<figure>{img(k, nm)}<figcaption><b>{e(nm)}</b><span>{e(r)}</span></figcaption></figure>' for k, nm, r in kw["items"])
        a = f'<h2>{e(t)}</h2><div class="row">{figs}</div>{cap(kw.get("credit", ""))}'
    elif kind == "pair":
        (ka, na), (kb, nb) = kw["a"], kw["b"]
        extra = para(kw.get("text", ""))
        lede = f'<div class="lede">{extra}</div>' if extra else ""
        a = f'''<div class="head"><h2>{e(t)}</h2>{lede}</div><div class="duo">
<figure>{img(ka, na)}<figcaption>{e(na)}</figcaption></figure>
<figure>{img(kb, nb)}<figcaption>{e(nb)}</figcaption></figure></div>{cap(kw.get("credit", ""))}'''
    elif kind == "chart":
        note = f'<p class="note">{e(kw["note"])}</p>' if kw.get("note") else ""
        a = f'<h2>{e(t)}</h2><div class="svg">{kw["svg"]}</div>{note}'
    elif kind == "chain":
        a = f'<h2>{e(t)}</h2>{kw["html"]}'
    elif kind == "salon":
        a = f'''<div class="work">{img(kw["main"], t)}</div><div class="other">{img(kw["other"], kw.get("other_alt", ""))}</div>
<h2 class="title">{e(t)}</h2><div class="context">{para(kw.get("text", ""))}</div>{cap(kw.get("credit", ""))}'''
    elif kind == "list":
        rows = "".join(f'<li><span>{e(k)}</span><b>{e(v)}</b></li>' for k, v in kw["rows"])
        a = f'<h2>{e(t)}</h2><ul class="facts">{rows}</ul><p class="note">{e(kw.get("note", ""))}</p>'
    elif kind == "credits":
        items = "".join(f'<li>{e(c.get("artist") or "Nezināms autors")}, <i>{e(c["file"])}</i>, {e(c["license"])}</li>' for c in CREDITS.values())
        a = (f'<h2>Bildes un avoti</h2><p class="lede-s">{e(kw.get("lede", ""))}</p>'
             f'<ul class="credits">{items}</ul>')
        notes = "Bilžu autori un licences."
    return (f'<section class="slide s-{kind}{cls}" id="s{n}" data-n="{n}" aria-label="Slaids {n}">'
            f'{a}<aside class="notes">{e(notes)}</aside></section>')



def build(title, desc, og_image, theme="salon"):
    body = "\n".join(render(i, k, kw) for i, (k, kw) in enumerate(SLIDES))
    tpl = open(os.path.join(ROOT, "scripts/template.html")).read()
    out = (tpl.replace("<!--SLIDES-->", body).replace("{{COUNT}}", str(len(SLIDES)))
           .replace("{{TITLE}}", e(title)).replace("{{DESC}}", e(desc)).replace("{{OG}}", og_image)
           .replace("{{THEME}}", theme))
    open(os.path.join(DIR, "index.html"), "w").write(out)
    print(f"{len(SLIDES)} slaidi -> {os.path.relpath(DIR, ROOT)}/index.html")

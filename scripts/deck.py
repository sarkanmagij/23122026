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
LANG = "lv"
e = html.escape


def T(lv, en):
    """Teksts pašreizējā valodā."""
    return en if LANG == "en" else lv


def set_lang(lang):
    global LANG
    LANG = lang
    SLIDES.clear()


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
        a = f'''<div class="work">{img(kw["main"], kw.get("main_alt", t), eager=True)}</div>
<div class="other">{img(kw["other"], kw.get("other_alt", ""), eager=True)}</div>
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
        if kw.get("fit") == "contain":
            cls += " p-contain"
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
        items = "".join(f'<li>{e(c.get("artist") or T("Nezināms autors", "Unknown artist"))}, <i>{e(c["file"])}</i>, {e(c["license"])}</li>' for c in CREDITS.values())
        a = (f'<h2>{T("Bildes un avoti", "Pictures and sources")}</h2><p class="lede-s">{e(kw.get("lede", ""))}</p>'
             f'<ul class="credits">{items}</ul>')
        notes = T("Bilžu autori un licences.", "Picture credits and licences.")
    return (f'<section class="slide s-{kind}{cls}" id="s{n}" data-n="{n}" aria-label="{T('Slaids', 'Slide')} {n}">'
            f'{a}<aside class="notes">{e(notes)}</aside></section>')



def map_markup(md):
    """Karte overlay logam (taustiņš M): fons + JSON ar vietām un notikumiem."""
    if not md:
        return ""
    md = dict(md)
    if md["kind"] == "geo":
        land = json.load(open(os.path.join(DIR, "data/land.json")))
        lon0, lat0, lon1, lat1 = land["bbox"]
        for p in md["places"].values():
            p["x"] = round((p["lon"] - lon0) / (lon1 - lon0) * 100, 2)
            p["y"] = round((lat1 - p["lat"]) / (lat1 - lat0) * 100, 2)
        md["aspect"] = round(land["w"] / land["h"], 4)
        bg = (f'<svg class="mapbg" viewBox="0 0 {land["w"]} {land["h"]}" preserveAspectRatio="none" aria-hidden="true">'
              f'<path d="{land["d"]}"/></svg>')
    else:
        bg = f'<img class="mapbg" src="{md["image"]}" alt="" loading="lazy">'
    data = json.dumps({k: v for k, v in md.items() if k not in ("image",)}, ensure_ascii=False).replace("</", "<\\/")
    close = T("Aizvērt (M)", "Close (M)")
    hint = T("← → notikumi · M vai Esc aizvērt", "← → events · M or Esc to close")
    return f'''<div class="mapov" id="mapov" hidden role="dialog" aria-modal="true" aria-label="{e(md["title"])}">
<div class="mapcard">
<header><h2>{e(md["title"])}</h2><span class="maphint">{hint}</span><button type="button" class="mapclose" aria-label="{close}">×</button></header>
<div class="mapbody"><div class="mapwrap"><div class="mapbox" style="aspect-ratio:{md["aspect"]}">{bg}<div class="pins"></div></div></div>
<div class="mapinfo"><p class="myr"></p><h3 class="mtitle"></h3><p class="mtext"></p><p class="mplace"></p>
<div class="mnav"><button type="button" class="mprev" aria-label="←">←</button><button type="button" class="mnext" aria-label="→">→</button></div></div></div>
<div class="mapslider"><input type="range" min="0" value="0" aria-label="{T("Laika līnija", "Timeline")}"><div class="ticks"></div></div>
</div></div>
<script type="application/json" id="mapdata">{data}</script>'''


def build(title, desc, og_image, theme="salon", map_data=None):
    body = "\n".join(render(i, k, kw) for i, (k, kw) in enumerate(SLIDES))
    tpl = open(os.path.join(ROOT, "scripts/template.html")).read()
    en = LANG == "en"
    fname = "en.html" if en else "index.html"
    out = (tpl.replace("<!--SLIDES-->", body).replace("{{COUNT}}", str(len(SLIDES)))
           .replace("{{TITLE}}", e(title)).replace("{{DESC}}", e(desc)).replace("{{OG}}", og_image)
           .replace("{{THEME}}", theme).replace("{{LANG}}", LANG)
           .replace("{{LV_ON}}", "" if en else " on").replace("{{EN_ON}}", " on" if en else "")
           .replace("{{HOME}}", "/en.html" if en else "/")
           .replace("{{HOME_LABEL}}", T("← Sākums", "← Home"))
           .replace("<!--MAP-->", map_markup(map_data))
           .replace("{{HELP}}", T("← → slaidi · F pilnekrāns · N piezīmes · M karte · L valoda · cipars + Enter: uz slaidu",
                                  "← → slides · F fullscreen · N notes · M map · L language · number + Enter: go to slide")))
    open(os.path.join(DIR, fname), "w").write(out)
    print(f"{len(SLIDES)} slaidi -> {os.path.relpath(DIR, ROOT)}/{fname}")

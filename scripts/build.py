#!/usr/bin/env python3
"""Saliek index.html no slaidu saraksta zemāk.

Palaid: python3 scripts/build.py
Katrs slaids ir viens S(...) izsaukums: izkārtojums, īss teksts un runātāja piezīmes.
Slaidā paliek viena doma, viss pārējais iet piezīmēs (taustiņš N).
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIZES = json.load(open(os.path.join(ROOT, "img/sizes.json")))
CREDITS = json.load(open(os.path.join(ROOT, "data/credits.json")))
ORIG = {int(k): v for k, v in json.load(open(os.path.join(ROOT, "data/orig_notes.json"))).items()}

e = html.escape
SLIDES = []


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


# ---------------------------------------------------------------- grafiki (SVG)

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


def svg_generosity():
    rows = [("Parādi, ko nomaksā cars", 140000, "~140 000 rubļu, vienreiz"),
            ("Pensija atraitnei", 5000, "5 000 rubļu gadā"),
            ("Pensija katram dēlam", 1500, "1 500 rubļu gadā")]
    x0, bw = 360, 720
    out = ['<svg viewBox="0 0 1300 340" role="img" aria-label="Cara izmaksas pēc Puškina nāves">']
    for i, (label, v, txt) in enumerate(rows):
        y = 20 + i * 110
        w = max(8, bw * v / 140000)
        out.append(f'<text x="{x0-28}" y="{y+46}" text-anchor="end" class="t-lab">{e(label)}</text>')
        out.append(f'<rect x="{x0}" y="{y+8}" width="{w:.0f}" height="60" fill="{RED if i == 0 else MUTED}"/>')
        if i == 0:
            out.append(f'<text x="{x0+24}" y="{y+48}" class="t-val" fill="{PAPER}">{e(txt)}</text>')
        else:
            out.append(f'<text x="{x0+w+20:.0f}" y="{y+48}" class="t-val">{e(txt)}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_volumes():
    out = ['<svg viewBox="0 0 1300 360" role="img" aria-label="Sējumu skaits: Puškins 16, Dimā līdz 1000">']
    data = [("Puškins", 16, "16 sējumi: pilnais akadēmiskais izdevums", INK),
            ("Dimā", 1000, "līdz 1000+ sējumu, ko viņam piedēvē", RED)]
    for i, (n, v, t, c) in enumerate(data):
        y = 70 + i * 160
        w = max(12, 1240 * v / 1000)
        out.append(f'<text x="0" y="{y-18}" class="t-lab">{n}</text>')
        out.append(f'<rect x="0" y="{y}" width="{w:.0f}" height="76" fill="{c}"/>')
        if w < 600:
            out.append(f'<text x="{w+24:.0f}" y="{y+50}" class="t-val">{e(t)}</text>')
        else:
            out.append(f'<text x="28" y="{y+50}" class="t-val" fill="{PAPER}">{e(t)}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_dumas_works():
    plays = [(1829, "Anrī III un viņa galms"), (1831, "Antonijs"), (1832, "Nelas tornis"), (1836, "Kīns")]
    novels = [(1840, "Paukošanas skolotājs"), (1844, "Trīs musketieri"), (1844, "Grāfs Monte Kristo"),
              (1845, "Divdesmit gadus vēlāk"), (1845, "Karaliene Margo"), (1846, "Monsoro dāma"),
              (1847, "Vikonts de Braželons"), (1850, "Melnā tulpe"), (1859, "Kaukāzs")]
    x = lambda yr: 60 + (yr - 1826) / (1862 - 1826) * 1180
    base = 150
    out = ['<svg viewBox="0 0 1300 470" role="img" aria-label="Dimā slavenākie darbi pa gadiem: lugas līdz 1836, romāni no 1840">',
           f'<line x1="30" y1="{base}" x2="1270" y2="{base}" stroke="{MUTED}" stroke-width="2"/>']
    for yr in range(1830, 1865, 5):
        out.append(f'<text x="{x(yr):.0f}" y="{base+44}" text-anchor="middle" class="t-axis">{yr}</text>')
    out.append(f'<line x1="{x(1837):.0f}" y1="20" x2="{x(1837):.0f}" y2="{base+14}" stroke="{RED}" stroke-width="3" stroke-dasharray="10 7"/>')
    out.append(f'<text x="{x(1837)+14:.0f}" y="40" class="t-red">1837: Puškina duelis</text>')
    seen = {}
    for yr, _ in plays + novels:
        k = seen.get(yr, 0)
        seen[yr] = k + 1
        col = MUTED if yr < 1837 else RED
        out.append(f'<circle cx="{x(yr):.0f}" cy="{base - k*30}" r="12" fill="{col}"/>')
    out.append(f'<text x="30" y="260" class="t-head" style="font-size:38px">Pirms: lugas</text>')
    for i, (yr, n) in enumerate(plays):
        out.append(f'<text x="30" y="{306 + i*38}" class="t-small"><tspan fill="{MUTED}">{yr}</tspan>  {e(n)}</text>')
    out.append(f'<text x="560" y="260" class="t-head" style="font-size:38px" fill="{RED}">Pēc: romāni</text>')
    for i, (yr, n) in enumerate(novels):
        cx, cy = (560, 306 + i*38) if i < 4 else (930, 306 + (i-4)*38)
        out.append(f'<text x="{cx}" y="{cy}" class="t-small"><tspan fill="{RED}">{yr}</tspan>  {e(n)}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_shift():
    x = lambda yr: 170 + (yr - 1795) / (1875 - 1795) * 1100
    out = ['<svg viewBox="0 0 1300 360" role="img" aria-label="Puškina un Dimā dzīves un rakstīšanas laiks">']
    for yr in range(1800, 1880, 10):
        out.append(f'<line x1="{x(yr):.0f}" y1="40" x2="{x(yr):.0f}" y2="310" stroke="{LINE}" stroke-width="1"/>')
        out.append(f'<text x="{x(yr):.0f}" y="342" text-anchor="middle" class="t-axis">{yr}</text>')
    rows = [("Puškins", 1799, 1837, 1814, INK), ("Dimā", 1802, 1870, 1829, RED)]
    for i, (n, b, d, start, c) in enumerate(rows):
        y = 70 + i * 120
        out.append(f'<text x="0" y="{y+44}" class="t-lab">{n}</text>')
        out.append(f'<rect x="{x(b):.0f}" y="{y}" width="{x(d)-x(b):.0f}" height="66" fill="{c}" opacity=".16"/>')
        out.append(f'<rect x="{x(start):.0f}" y="{y}" width="{x(d)-x(start):.0f}" height="66" fill="{c}"/>')
        out.append(f'<text x="{x(d)-16:.0f}" y="{y+43}" text-anchor="end" class="t-val" fill="{PAPER}">raksta {start}–{d}</text>')
    out.append(f'<line x1="{x(1837):.0f}" y1="30" x2="{x(1837):.0f}" y2="318" stroke="{GOLD}" stroke-width="4"/>')
    out.append(f'<text x="{x(1837)+10:.0f}" y="26" class="t-small">1837</text>')
    out.append("</svg>")
    return "".join(out)


def svg_jan1837():
    pts = [("4. nov. 1836", "Anonīms „ragneša diploms”"), ("10. janv.", "Dantess apprec Sašas sievasmāsu"),
           ("26. janv.", "Saša raksta Hekernam. Ne laipni"), ("27. janv., ~17.00", "Melnā upīte"),
           ("29. janv., 14.45", "Saša mirst")]
    out = ['<svg viewBox="0 0 1300 320" role="img" aria-label="Notikumi no 1836. gada novembra līdz 1837. gada janvārim">',
           f'<line x1="40" y1="130" x2="1260" y2="130" stroke="{INK}" stroke-width="3"/>']
    for i, (d, t) in enumerate(pts):
        cx = 110 + i * 270
        last = i >= 3
        out.append(f'<circle cx="{cx}" cy="130" r="{17 if last else 11}" fill="{RED if last else INK}"/>')
        out.append(f'<text x="{cx}" y="86" text-anchor="middle" class="t-lab">{e(d)}</text>')
        for j, l in enumerate(wrap(t, 18)):
            out.append(f'<text x="{cx}" y="{190 + j*36}" text-anchor="middle" class="t-small">{e(l)}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_venn():
    out = ['<svg viewBox="0 0 1300 620" role="img" aria-label="Puškina un Dimā kopīgās iezīmes">',
           f'<circle cx="500" cy="320" r="300" fill="{INK}" fill-opacity=".05" stroke="{INK}" stroke-width="2"/>',
           f'<circle cx="800" cy="320" r="300" fill="{RED}" fill-opacity=".07" stroke="{RED}" stroke-width="2"/>',
           '<text x="300" y="40" text-anchor="middle" class="t-head">Puškins</text>',
           f'<text x="1000" y="40" text-anchor="middle" class="t-head" fill="{RED}">Dimā</text>']
    left = ["Dzejnieks", "Maskava, 1799", "Uz Eiropu", "neizlaiž"]
    right = ["Romānists", "Villērkotrē,", "1802", "Parīzē kā mājās"]
    mid = ["Aleksandrs", "Sprogaini mati", "Ģenerālis ar Āfrikas", "saknēm ģimenē", "Franču valoda", "Parādi", "Dēls Aleksandrs"]
    for i, t in enumerate(left):
        out.append(f'<text x="335" y="{250 + i*48}" text-anchor="middle" class="t-val">{e(t)}</text>')
    for i, t in enumerate(right):
        out.append(f'<text x="965" y="{250 + i*48}" text-anchor="middle" class="t-val">{e(t)}</text>')
    for i, t in enumerate(mid):
        out.append(f'<text x="650" y="{180 + i*46}" text-anchor="middle" class="t-mid" style="font-size:30px">{e(t)}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_two_places():
    rows = [("1824", "Trimdā Mihailovskā", "Parīzē piedzimst dēls"),
            ("1829", "Ceļo uz Arzrumu", "Parīzē triumfē „Anrī III”"),
            ("1830", "Holēras karantīnā Boldinā", "Uz barikādēm Jūlija revolūcijā"),
            ("1837", "Ārsti apliecina nāvi", "Jau 8. gadu slavens dramaturgs")]
    out = ['<svg viewBox="0 0 1300 470" role="img" aria-label="Kur Puškins un Dimā bija vienos un tajos pašos gados">',
           '<text x="320" y="36" class="t-head" text-anchor="middle">Puškins Krievijā</text>',
           f'<text x="980" y="36" class="t-head" text-anchor="middle" fill="{RED}">Dimā Francijā</text>']
    for i, (y, a, b) in enumerate(rows):
        cy = 118 + i * 96
        out.append(f'<line x1="20" y1="{cy+34}" x2="1280" y2="{cy+34}" stroke="{LINE}"/>')
        out.append(f'<text x="650" y="{cy+10}" text-anchor="middle" class="t-year">{y}</text>')
        out.append(f'<text x="560" y="{cy+8}" text-anchor="end" class="t-val">{e(a)}</text>')
        out.append(f'<text x="740" y="{cy+8}" class="t-val" fill="{RED}">{e(b)}</text>')
    out.append("</svg>")
    return "".join(out)


def chain_html():
    items = [("peter_young", "Pēteris I", "1698: atgriežas „cits”"),
             ("ironmask", "Dzelzs maska", "1698: Bastīlijā"),
             ("dumas_nadar", "Dimā", "raksta par masku"),
             ("tropinin", "Puškins", "zina par Pēteri")]
    parts = []
    for i, (k, n, t) in enumerate(items):
        parts.append(f'<figure class="link">{img(k, n)}<figcaption><b>{e(n)}</b><span>{e(t)}</span></figcaption></figure>')
    return f'<div class="chain">{"".join(parts)}</div>'


# ---------------------------------------------------------------- slaidi

S("title", main="kiprensky", other="ruslan_cover", title="Aleksandrs Sergejevičs Puškins",
  text="Dzīve un daiļrade. 1799–1837.", by="Igors Uhaņs · 2026. gada 23. decembris",
  credit="O. Kiprenskis, 1827", notes=ORIG[0])

S("word", text="Lai saprastu Puškinu,\njāsāk 1697. gadā.", sub="Ar Pēteri I", dark=True,
  notes="Poperečnija „Реальная история” sērija sākas tieši tā: pirms Puškina vispirms Pēteris I. Iedvesma: Daņila Poperečnijs (2016–2017).")

S("pair", a=("peter_young", "Pēteris I, 1698"), b=("peter_old", "Pēteris I, 1717"),
  title="Aizbrauc uz Eiropu. Atgriežas kāds cits.",
  credit="G. Knellers, 1698; Ž.-M. Natjē, 1717",
  notes="Lielā sūtniecība 1697–1698. Konspirologi: aizbrauca jauns, gudrs patriots, atgriezās izskatīties pēc 40 gadiem, ar citu kājas izmēru, aizmirsis krievu valodu. Fakts: Knellera portrets tapis Anglijā 1698. gadā, Natjē 1717. gadā. Kas notiek ar cilvēku 19 gados, katrs var spriest pats.")

S("portrait", img="evdokia", title="Atgriežas, un sievu uzreiz uz klosteri",
  text="Jevdokija Lopuhina, 1698. Pirms tam viņš rakstīja, ka ilgojas.", credit="Nezināms autors, 18. gs.",
  notes="Fakts: 1698. gadā Pēteris piespiež Jevdokiju iet klosterī. Konspirologi: īstais Pēteris to nekad nebūtu darījis.")

S("pair", a=("menshikov", "Aleksandrs Menšikovs"), b=("newton", "Īzaks Ņūtons"),
  title="1714: Menšikovs kļūst par Londonas Karaliskās biedrības biedru",
  text="Vēstuli paraksta Ņūtons. Par ko? Konspirologi zina.",
  credit="Nezināms autors (Metropolitēna muzejs, CC0); G. Knellers, 1689",
  notes="Fakts: Menšikovu tiešām 1714. gadā uzņēma Karaliskajā biedrībā, un vēstuli parakstīja Ņūtons kā prezidents. Poperečnija versija: Menšikovs vadīja dubultnieku Eiropas slepenās ložas uzdevumā.")

S("portrait", img="ironmask", title="1698: Bastīlijā ieved ieslodzīto maskā",
  text="Tas pats gads, kad Pēteris atgriežas. Konspirologi: tas ir īstais Pēteris. Atcerieties šo masku.",
  credit="Š. Laplants pēc A. de Nēvila",
  notes="Fakts: ieslodzītais ar masku (melna samta, nevis dzelzs) Bastīlijā nonāk 1698. gada septembrī. Kurš par viņu uzrakstīja romānu, atklāsim vēlāk (Dimā, „Vikonts de Braželons”, 1847–1850).")

S("portrait", img="gannibal", title="Pētera audzēknis Ābrams Hanibals",
  text="Dzimis Āfrikā, bērnībā atvests pie Pētera I. Beidz kā ģenerālanšefs. Un viņa mazmazdēls ir… Saša.",
  credit="A. Hanibala krūšutēls Petrovskā (foto: Ludushka, CC BY-SA 3.0)",
  notes=ORIG[3] + " Māte Nadežda Hanibala (1775–1836) ir Hanibala mazmeita. Poperečnijs: tieši tāpēc Puškins no paša sākuma zināja, ka Pēteri nomainīja. Par vecvectēvu Saša sāk romānu „Pētera Lielā moris”. Nepabeidz. Pazīstama sajūta.")

S("number", n="20", text="gadu vecumā viņš pabeidz „Ruslanu un Ludmilu”.\nKo 20 gados izdarīji tu? Tieši tā. Turpinām.",
  img="ruslan_cover", credit="Pirmā izdevuma titullapa, 1820", notes=ORIG[1])

S("portrait", img="tropinin", title="Draugiem vienkārši Saša",
  text="Dzimis 1799. gadā Maskavā. Dzimšanas dienas viņam ir divas: pēc vecā stila 26. maijā, pēc jaunā 6. jūnijā.",
  credit="V. Tropiņins, 1827",
  notes=ORIG[2] + " Sprogaini mati, mazs augums, mute bez bremzēm. Pirmā publikācija 15 gados. Mēs tajā vecumā rakstījām statusus.")

S("full", img="lyceum", title="Carskoje Selo licejs, 1811–1817",
  text="Impērijas elites inkubators. Iesauka licejā: „Francūzis”. Atcerieties šo.", credit="Licejs 1820. gados",
  notes="Franciski Saša runā kopš bērnības, licejā iesauka „Francūzis”. Tas vēl noderēs.")

S("word", text="Pēterburga, 1817–1820.\nDarbs ir. Strādāt nav kad.",
  notes=ORIG[4] + " Norīkots Ārlietu kolēģijā. „Zaļā lampa”: literatūras pulciņš, oficiāli dzeja, faktiski dzīres ar programmu. 1820. gada maijā Sašu „pārceļ” uz dienvidiem.")

S("number", n="~29 → 0", text="dueļu izaicinājumu, un neviens nogalināts pretinieks.\nCiti krāj markas.",
  notes="Dueļu skaits avotos atšķiras no 15 līdz 29. Nogalināto vai smagi ievainoto pretinieku: 0. Vairāk trokšņa nekā šāvienu. Dantesu viņš izaicina divreiz: pirmo reizi atsauc, otro diemžēl ne.")

S("number", n="Nr. 36", text="Sašas numurs Maskavas policijas kāršu spēlmaņu sarakstā.\nTopā, bet bez medaļas.",
  notes=ORIG[6] + " Šampanieši Kliko, Moē, Aī ir pieminēti „Oņeginā”: produktu izvietošana 1820. gados.")

S("full", img="map_pushkin", fit="contain", title="Visur, tikai ne Parīzē",
  text="Kišiņeva, Odesa, Mihailovska. Vienīgā reize aiz robežas: Arzruma, 1829. Bez atļaujas, protams.",
  credit="Shematiska karte, mērogs aptuvens", notes=ORIG[5] + " Parīzi viņš lūdza vairākkārt. Cars teica „nē”.")

S("portrait", img="nicholas", title="Kopš 1826. gada viņa cenzors ir pats cars",
  text="Nikolajs I. Mikromenedžments, 19. gadsimts.", credit="G. fon Botmans, Nikolajs I",
  notes="1833. gadā Saša saņem kambarjunkura pakāpi, ko parasti dod jaunekļiem. Sašam ir 34. Viņš ir sajūsmā. Nē. Uz ārzemēm viņu neizlaiž ne reizi.")

S("number", n="~140 000", text="rubļu parāds nāves brīdī.\nPaturiet prātā.", notes=ORIG[8])

S("word", text="Ģimenes drāma", sub="jeb kā sabojāt Ziemassvētku vakariņas")

S("gallery", items=[("natalia", "Natālija", "sieva, kopš 1831"), ("dantes", "Žoržs Dantess", "čoms, vēlāk svainis"),
                    ("ekaterina", "Jekaterina", "sievasmāsa, no 1837. gada Dantesa sieva")],
  title="Saša šaujas ar savu svaini", credit="A. Brjullovs; nezināms autors; L. Sabatjē",
  notes=ORIG[9] + " " + ORIG[10])

S("chart", title="Kā sabojāt janvāri piecos soļos", svg=svg_jan1837(),
  note="Datumi pēc vecā stila. Pēc jaunā: duelis 8. februārī, nāve 10. februārī.", notes=ORIG[11])

S("full", img="duel_19c", title="27. janvāris, ap 17.00. Melnā upīte.",
  text="Dantess šauj pirmais. Saša no zemes trāpa viņam rokā.", credit="A. Volkovs, 19. gs.",
  notes="Sekundanti: Konstantīns Danzass un vikonts d’Aršiaks. Krītot pistolē iebirst sniegs, Danzass pasniedz rezerves.")

S("full", img="duel_plan", fit="contain", title="Noteikumi rakstiski, kā pieklājas",
  text="20 soļi, barjeras. Saša pirms tam gaida konditorejā. Jā, konditorejā.", credit="Shēma",
  notes="Noteikumus sekundanti pieraksta ap 14.30. Laiks: „piektā stunda”. Vieta: aiz Komandanta vasarnīcas.")

S("number", n="46 h", text="no šāviena līdz nāvei.\nPaspēj atvadīties un apmainīties zīmītēm ar caru.",
  notes=ORIG[12] + " Konspirologi (Poperečnijs) jautā: kurš ar lodi vēderā divas dienas raksta zīmītes?")

S("chart", title="Cars, kurš viņu cenzēja, samaksā visu", svg=svg_generosity(),
  note="Arī darbus izdod uz valsts rēķina. Dzīvam Sašam tādas paketes nebija.",
  notes="Sekundants Danzass par draudzību dabū 2 mēnešus Pētera un Pāvila cietoksnī. Dantesam atņem pakāpes un izraida no Krievijas.")

S("word", text="Un tad sākas dīvainības.", dark=True)

S("full", img="moika", title="Bēres maina adresi",
  text="Ielūgumos Īzaka katedrāle. Zārku naktī aizved uz mazo Staļļu baznīcu. Ieeja ar biļetēm, kā koncertā.",
  credit="Moikas krastmala 12 (foto: Florstein, CC BY-SA 4.0)",
  notes="Rīkojumu par slepenu pārvešanu dod Nikolajs I. Oficiālais iemesls: bailes no nemieriem.")

S("full", img="grave", title="Naktī, aiznaglotā kastē, ~400 km",
  text="Apglabā 6. februāra rītausmā Svjatogorskas klosterī. Sieva nepiedalās. Nekā aizdomīga.",
  credit="Puškina kaps (foto: Alexxx1979, CC BY-SA 4.0)", notes=ORIG[13])

S("salon", main="repin_onegin", other="ruslan_cover", title="Pat dekorācijas nenomainīja",
  text="1828: „Oņegina” 6. nodaļā dzejnieks krīt duelī. Ziema, sniegs, greizsirdība.\n1837: tas pats.",
  credit="I. Repins, „Oņegina un Ļenska duelis”, 1899", other_alt="Ruslans un Ludmila",
  notes=ORIG[14] + " Starp abiem notikumiem ir astoņi gadi un desmit mēneši.")

S("full", img="deathmask", fit="contain", title="Ja nu Saša nenomira?", dark=True, credit="Puškina nāves maska",
  notes=ORIG[15])

S("list", title="Ja tā bija izrāde, Saša ir ģēnijs",
  rows=[("Parādi", "nomaksā cars"), ("Ģimene", "saņem pensiju"), ("Cenzors un uzraudzība", "beidzas vienā dienā"),
        ("Eiropa", "beidzot vaļā")],
  note="Katra rinda ir dokumentēts fakts. Virsraksts ir pieņēmums. Mēs tikai uzdodam jautājumus.", notes=ORIG[16])

S("portrait", img="pushkin_drawing", title="Puškins, cara aģents",
  text="Trimdas ir aizsegs. Kurš vēl runā franciski kā dzimtajā valodā un prot rakstīt romānus?",
  credit="A. Puškina zīmējums manuskriptā",
  notes="Poperečnija versija: dumpinieka tēls bija kopīgi ar Nikolaju I izdomāts, lai izskaidrotu prombūtni. Īstenībā Saša bija misijās.")

S("full", img="dumas_nadar", title="Tikmēr Parīzē…", text="Arī Aleksandrs. Arī sprogains. Arī parādos.",
  credit="Nadārs, 1855", dark=True, side="right", pos="50% 12%", notes=ORIG[17])

S("pair", a=("tropinin", "Puškins, 1827"), b=("dumas_young", "Dimā, 1829"),
  title="Noskuj bakenbārdas. Uzaudzē ūsas.",
  credit="V. Tropiņins; A. Devērija",
  notes="Poperečnija versija: Puškins vienkārši nodzina bakenbārdas un uzaudzēja ūsas. Fotogrāfiju nav, pirkstu nospiedumu nav, kurš pārbaudīs?")

S("chart", title="Vai nu ģēnijs, vai viņu ir vairāki", svg=svg_volumes(),
  note="Tūkstoš sējumu viņam piedēvē. Atbilde būs beigās.",
  notes="Jautājums zālei: vai viens cilvēks var uzrakstīt tūkstoš sējumu? Atbilde būs faktu pārbaudē.")

S("chart", title="Slavenākie romāni: tikai pēc 1837. gada", svg=svg_dumas_works(),
  note="Līdz 1837. gadam Dimā ir dramaturgs. Lielie romāni sākas 1840. gados.", notes=ORIG[18])

S("chart", title="Viens beidz maiņu, otrs sāk", svg=svg_shift(), note="Mēs neko neapgalvojam.",
  notes="Puškina pēdējais lielais darbs „Kapteiņa meitiņa” iznāk 1836. gadā.")

S("salon", main="dantes_rock", other="dantes", title="d’Anthès → Dantès",
  text="Šāvējs 1837. gadā. Grāfs Monte Kristo 1844. gadā. Franciski abus izrunā vienādi.",
  credit="F.-L. Fransē, „Dantess uz klints”; Ž. Dantesa portrets", other_alt="Žoržs Dantess", notes=ORIG[19])

S("full", img="chateau_if", title="Izbēg no cietokšņa mirušā vietā",
  text="Edmons Dantess pamet If cietoksni līķa maisā un atgriežas ar citu vārdu. Tīrā izdoma, protams.",
  credit="If cietoksnis (foto: Marian78ro, CC BY-SA 4.0)",
  notes="Poperečnijs: Puškins romānā vienkārši apraksta, kā pats aizlaidās, izliekoties par mirušu.")

S("chain", title="Viss savienojas", html=chain_html(),
  notes="Šeit lēnām savelc visu kopā. Poperečnija loģika: Puškins zina par Pētera nomaiņu, strādā caram, un kā Dimā raksta par masku tā, lai visi domātu par karaļa dvīni.")

S("portrait", img="pushkin_doodle", title="1840: Dimā raksta par dekabristiem",
  text="„Paukošanas skolotājs”. Detaļas kā cilvēkam, kurš pats tur bijis. Nikolajs I grāmatu aizliedz.",
  credit="A. Puškina zīmējumi manuskriptā",
  notes=ORIG[20] + " Puškina liceja draugi Puščins un Kihelbekers bija dekabristi.")

S("number", n="1839", text="gadā izgudro dagerotipu. Puškina fotogrāfiju nav.\nĻoti ērti.",
  notes="Poperečnijs: fotogrāfiju nav, DNS nav, pirkstu nospiedumu nav. Ko viņam Parīzē teiks? „Jūs esat līdzīgs Puškina portretam”? „Jā, man visi tā saka.”")

S("salon", main="caucase", other="map_dumas", title="1855: mirst Nikolajs I. 1858: Dimā brauc uz Krieviju",
  text="„Pirmo reizi”. Pēterburga, Maskava, Volga, Kaukāzs. Tiflisas pirtis, kuras Puškins slavēja 1829. gadā.",
  credit="Ž.-P. Muanē, „Kaukāzs” afiša", other_alt="Dimā maršruts",
  notes=ORIG[21] + " Visu ceļu viņu slepeni novēro cara policija. Kā vecos laikos.")

S("pair", a=("kiprensky", "Aleksandrs Puškins"), b=("dumas_nadar", "Aleksandrs Dimā"),
  title="Divi Sašas, viena seja", text="Vecuma starpība: trīs gadi. Vienā telpā kopā nav manīti.",
  credit="O. Kiprenskis, 1827; Nadārs, 1855", notes=ORIG[22])

S("chart", title="Saliekam blakus un neko neapgalvojam", svg=svg_venn(), notes=ORIG[23])

S("pair", a=("gannibal", "Ābrams Hanibals"), b=("general_dumas", "Tomā Aleksandrs Dimā"),
  title="Ģenerālis ar Āfrikas saknēm. Abiem.",
  credit="Krūšutēls (foto: Ludushka, CC BY-SA 3.0); O. Pišā",
  notes="Tomā Aleksandrs Dimā (1762–1806), dzimis Sandomingo, verdzībā turētas afrikānietes dēls, Francijas armijas pirmais melnādainais ģenerālis. Poperečnijs: Dimā pats jaucās, vai melnādains bija vecvectēvs, vecmāmiņa vai vectēvs.")

S("salon", main="musketeers", other="ruslan_cover", title="Lasīju abus. Tā ir viena roka.",
  text="Četri jātnieki ceļā. Nolaupītā skaistule. Ļaundaris. Dueļi un nodevība.",
  credit="Ž. Ijuo pēc M. Leluāra, „Trīs musketieri”; „Ruslans un Ludmila”, 1820", other_alt="Ruslans un Ludmila",
  notes=ORIG[24])

S("word", text="„Saša, tu man vajadzīgs Parīzē.\nTikai šoreiz bez trimdas.”", sub="Nikolajs I, 1837. gads (konspirologu rekonstrukcija)", dark=True,
  notes="Poperečnija kulminācija: cars piedāvā inscenēt nāvi duelī. Puškins: „Vai varu mirt, aizstāvot sievietes godu? Un pagaidīsim, lai paspēju uzrakstīt dzejoļus ar mājieniem par savu nāvi.” Ideāla aiziešana no laulības ar attaisnojumu „esmu vajadzīgs valstij”. Kāpēc neviens par to nerunā? Puškins ir tautas dārgums, neviens neriskēs.")

S("word", text="Faktu pārbaude", dark=True, sub="Sliktā ziņa: Saša tomēr nomira")

S("chart", title="Viens cilvēks nevar būt divās vietās", svg=svg_two_places(), notes=ORIG[25])

S("portrait", img="maquet", title="Tūkstoš sējumu? Ārpakalpojums.",
  text="Ogists Makē raksta melnrakstus „Musketieriem” un „Monte Kristo”. Vēlāk tiesājas par autorību.",
  credit="K. Fabērs, 1847", notes=ORIG[26])

S("portrait", img="dantes", title="Dantès un d’Anthès? Sakritība.",
  text="Īstais Dantess kļūst par Francijas senatoru un nodzīvo līdz 83. Dzīve nav taisnīga.",
  credit="Ž. Dantesa portrets",
  notes="Dimā krieviski gandrīz neprata: Puškinu viņš pārcēla no citu sagatavotiem parindeņiem. Sašas nāves maska glabājas muzejā Moikas krastmalā 12.")

S("word", text="Katrs fakts bija patiess.\nNepatiesa bija tikai saikne starp tiem.",
  sub="Tā top jebkura laba sazvērestības teorija.", dark=True, notes=ORIG[27])

S("word", text="Sašam tas patiktu.\nAbiem Sašām.", sub="Paldies!",
  notes="Ja paliek laiks, vēl viena strofa no „Ruslana un Ludmilas”.")

S("credits")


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
        items = "".join(f'<li>{e(c["artist"] or "Nezināms autors")}, <i>{e(c["file"])}</i>, {e(c["license"])}</li>' for c in CREDITS.values())
        a = ('<h2>Bildes un avoti</h2><p class="lede-s">Visas bildes no Wikimedia Commons. Kartes un dueļa shēma: autora zīmējumi. '
             'Iedvesma stāstam: Daņila Poperečnija „Реальная история” (YouTube, 2016–2017).</p>'
             f'<ul class="credits">{items}</ul>')
        notes = "Bilžu autori un licences."
    return (f'<section class="slide s-{kind}{cls}" id="s{n}" data-n="{n}" aria-label="Slaids {n}">'
            f'{a}<aside class="notes">{e(notes)}</aside></section>')


def main():
    body = "\n".join(render(i, k, kw) for i, (k, kw) in enumerate(SLIDES))
    tpl = open(os.path.join(ROOT, "scripts/template.html")).read()
    out = tpl.replace("<!--SLIDES-->", body).replace("{{COUNT}}", str(len(SLIDES)))
    open(os.path.join(ROOT, "index.html"), "w").write(out)
    print(f"{len(SLIDES)} slaidi -> index.html")


if __name__ == "__main__":
    main()

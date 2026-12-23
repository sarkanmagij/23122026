#!/usr/bin/env python3
"""„Saņoka piedzīvojumi” / “Sasha’s Adventures”: satīra par to, kā Puškins kļuva par Dimā.

Palaid: python3 scripts/sanoks.py  →  sanoks/index.html (LV) un sanoks/en.html (EN)
Teksti: T("latviski", "in English").
"""
import json
import os

from deck import *  # noqa: F401,F403
import deck

init("sanoks")
ORIG_LV = {int(k): v for k, v in json.load(open(os.path.join(deck.DIR, "data/orig_notes.json"))).items()}
ORIG_EN = {int(k): v for k, v in json.load(open(os.path.join(deck.DIR, "data/orig_notes_en.json"))).items()}


def O(i):
    return ORIG_EN[i] if deck.LANG == "en" else ORIG_LV[i]


# ---------------------------------------------------------------- grafiki (SVG)

def svg_generosity():
    rows = [(T("Parādi, ko nomaksā cars", "Debts paid by the tsar"), 140000, T("~140 000 rubļu, vienreiz", "~140,000 roubles, once")),
            (T("Pensija atraitnei", "Widow’s pension"), 5000, T("5 000 rubļu gadā", "5,000 roubles a year")),
            (T("Pensija katram dēlam", "Pension for each son"), 1500, T("1 500 rubļu gadā", "1,500 roubles a year"))]
    x0, bw = 360, 720
    out = [f'<svg viewBox="0 0 1300 340" role="img" aria-label="{T("Cara izmaksas pēc Puškina nāves", "What the tsar paid after Pushkin’s death")}">']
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
    out = [f'<svg viewBox="0 0 1300 360" role="img" aria-label="{T("Sējumu skaits: Puškins 16, Dimā līdz 1000", "Volumes: Pushkin 16, Dumas up to 1,000")}">']
    data = [(T("Puškins", "Pushkin"), 16, T("16 sējumi: pilnais akadēmiskais izdevums", "16 volumes: the complete academic edition"), INK),
            (T("Dimā", "Dumas"), 1000, T("līdz 1000+ sējumu, ko viņam piedēvē", "up to 1,000+ volumes attributed to him"), RED)]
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
    plays = [(1829, T("Anrī III un viņa galms", "Henri III and His Court")), (1831, T("Antonijs", "Antony")),
             (1832, T("Nelas tornis", "The Tower of Nesle")), (1836, T("Kīns", "Kean"))]
    novels = [(1840, T("Paukošanas skolotājs", "The Fencing Master")), (1844, T("Trīs musketieri", "The Three Musketeers")),
              (1844, T("Grāfs Monte Kristo", "The Count of Monte Cristo")), (1845, T("Divdesmit gadus vēlāk", "Twenty Years After")),
              (1845, T("Karaliene Margo", "Queen Margot")), (1846, T("Monsoro dāma", "The Lady of Monsoreau")),
              (1847, T("Vikonts de Braželons", "The Vicomte of Bragelonne")), (1850, T("Melnā tulpe", "The Black Tulip")),
              (1859, T("Kaukāzs", "The Caucasus"))]
    x = lambda yr: 60 + (yr - 1826) / (1862 - 1826) * 1180
    base = 150
    out = [f'<svg viewBox="0 0 1300 470" role="img" aria-label="{T("Dimā slavenākie darbi pa gadiem", "Dumas’s best-known works by year")}">',
           f'<line x1="30" y1="{base}" x2="1270" y2="{base}" stroke="{MUTED}" stroke-width="2"/>']
    for yr in range(1830, 1865, 5):
        out.append(f'<text x="{x(yr):.0f}" y="{base+44}" text-anchor="middle" class="t-axis">{yr}</text>')
    out.append(f'<line x1="{x(1837):.0f}" y1="20" x2="{x(1837):.0f}" y2="{base+14}" stroke="{RED}" stroke-width="3" stroke-dasharray="10 7"/>')
    out.append(f'<text x="{x(1837)+14:.0f}" y="40" class="t-red">{T("1837: Puškina duelis", "1837: Pushkin’s duel")}</text>')
    seen = {}
    for yr, _ in plays + novels:
        k = seen.get(yr, 0)
        seen[yr] = k + 1
        col = MUTED if yr < 1837 else RED
        out.append(f'<circle cx="{x(yr):.0f}" cy="{base - k*30}" r="12" fill="{col}"/>')
    out.append(f'<text x="30" y="260" class="t-head" style="font-size:38px">{T("Pirms: lugas", "Before: plays")}</text>')
    for i, (yr, n) in enumerate(plays):
        out.append(f'<text x="30" y="{306 + i*38}" class="t-small"><tspan fill="{MUTED}">{yr}</tspan>  {e(n)}</text>')
    out.append(f'<text x="560" y="260" class="t-head" style="font-size:38px" fill="{RED}">{T("Pēc: romāni", "After: novels")}</text>')
    for i, (yr, n) in enumerate(novels):
        cx, cy = (560, 306 + i*38) if i < 4 else (930, 306 + (i-4)*38)
        out.append(f'<text x="{cx}" y="{cy}" class="t-small"><tspan fill="{RED}">{yr}</tspan>  {e(n)}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_shift():
    x = lambda yr: 170 + (yr - 1795) / (1875 - 1795) * 1100
    out = [f'<svg viewBox="0 0 1300 360" role="img" aria-label="{T("Puškina un Dimā rakstīšanas laiks", "When Pushkin and Dumas were writing")}">']
    for yr in range(1800, 1880, 10):
        out.append(f'<line x1="{x(yr):.0f}" y1="40" x2="{x(yr):.0f}" y2="310" stroke="{LINE}" stroke-width="1"/>')
        out.append(f'<text x="{x(yr):.0f}" y="342" text-anchor="middle" class="t-axis">{yr}</text>')
    rows = [(T("Puškins", "Pushkin"), 1799, 1837, 1814, INK), (T("Dimā", "Dumas"), 1802, 1870, 1829, RED)]
    for i, (n, b, d, start, c) in enumerate(rows):
        y = 70 + i * 120
        out.append(f'<text x="0" y="{y+44}" class="t-lab">{n}</text>')
        out.append(f'<rect x="{x(b):.0f}" y="{y}" width="{x(d)-x(b):.0f}" height="66" fill="{c}" opacity=".16"/>')
        out.append(f'<rect x="{x(start):.0f}" y="{y}" width="{x(d)-x(start):.0f}" height="66" fill="{c}"/>')
        out.append(f'<text x="{x(d)-16:.0f}" y="{y+43}" text-anchor="end" class="t-val" fill="{PAPER}">{T("raksta", "writing")} {start}–{d}</text>')
    out.append(f'<line x1="{x(1837):.0f}" y1="30" x2="{x(1837):.0f}" y2="318" stroke="{GOLD}" stroke-width="4"/>')
    out.append(f'<text x="{x(1837)+10:.0f}" y="26" class="t-small">1837</text>')
    out.append("</svg>")
    return "".join(out)


def svg_jan1837():
    pts = [(T("4. nov. 1836", "4 Nov 1836"), T("Anonīms „ragneša diploms”", "An anonymous “cuckold’s diploma”")),
           (T("10. janv.", "10 Jan"), T("Dantess apprec Sašas sievasmāsu", "Dantès marries Sasha’s sister-in-law")),
           (T("26. janv.", "26 Jan"), T("Saša raksta Hekernam. Ne laipni", "Sasha writes to Heeckeren. Not kindly")),
           (T("27. janv., ~17.00", "27 Jan, ~5 pm"), T("Melnā upīte", "The Black River")),
           (T("29. janv., 14.45", "29 Jan, 2.45 pm"), T("Saša mirst", "Sasha dies"))]
    out = [f'<svg viewBox="0 0 1300 320" role="img" aria-label="{T("Notikumi līdz duelim", "Events leading to the duel")}">',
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
    out = [f'<svg viewBox="0 0 1300 620" role="img" aria-label="{T("Puškina un Dimā kopīgās iezīmes", "What Pushkin and Dumas have in common")}">',
           f'<circle cx="500" cy="320" r="300" fill="{INK}" fill-opacity=".05" stroke="{INK}" stroke-width="2"/>',
           f'<circle cx="800" cy="320" r="300" fill="{RED}" fill-opacity=".07" stroke="{RED}" stroke-width="2"/>',
           f'<text x="300" y="40" text-anchor="middle" class="t-head">{T("Puškins", "Pushkin")}</text>',
           f'<text x="1000" y="40" text-anchor="middle" class="t-head" fill="{RED}">{T("Dimā", "Dumas")}</text>']
    left = [T("Dzejnieks", "Poet"), T("Maskava, 1799", "Moscow, 1799"), T("Uz Eiropu", "Not allowed"), T("neizlaiž", "into Europe")]
    right = [T("Romānists", "Novelist"), T("Villērkotrē,", "Villers-Cotterêts,"), "1802", T("Parīzē kā mājās", "At home in Paris")]
    mid = [T("Aleksandrs", "Alexander"), T("Sprogaini mati", "Curly hair"), T("Ģenerālis ar Āfrikas", "A general with African"),
           T("saknēm ģimenē", "roots in the family"), T("Franču valoda", "French"), T("Parādi", "Debts"), T("Dēls Aleksandrs", "A son named Alexander")]
    for i, t in enumerate(left):
        out.append(f'<text x="335" y="{250 + i*48}" text-anchor="middle" class="t-val">{e(t)}</text>')
    for i, t in enumerate(right):
        out.append(f'<text x="965" y="{250 + i*48}" text-anchor="middle" class="t-val">{e(t)}</text>')
    for i, t in enumerate(mid):
        out.append(f'<text x="650" y="{180 + i*46}" text-anchor="middle" class="t-mid" style="font-size:30px">{e(t)}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_two_places():
    rows = [("1824", T("Trimdā Mihailovskā", "Exiled at Mikhailovskoye"), T("Parīzē piedzimst dēls", "A son is born in Paris")),
            ("1829", T("Ceļo uz Arzrumu", "Travels to Arzrum"), T("Parīzē triumfē „Anrī III”", "“Henri III” triumphs in Paris")),
            ("1830", T("Holēras karantīnā Boldinā", "In cholera quarantine, Boldino"), T("Uz barikādēm Jūlija revolūcijā", "On the July Revolution barricades")),
            ("1837", T("Ārsti apliecina nāvi", "Doctors confirm his death"), T("Jau 8. gadu slavens dramaturgs", "A famous playwright for 8 years"))]
    out = [f'<svg viewBox="0 0 1300 470" role="img" aria-label="{T("Kur Puškins un Dimā bija vienos gados", "Where Pushkin and Dumas were in the same years")}">',
           f'<text x="320" y="36" class="t-head" text-anchor="middle">{T("Puškins Krievijā", "Pushkin in Russia")}</text>',
           f'<text x="980" y="36" class="t-head" text-anchor="middle" fill="{RED}">{T("Dimā Francijā", "Dumas in France")}</text>']
    for i, (y, a, b) in enumerate(rows):
        cy = 118 + i * 96
        out.append(f'<line x1="20" y1="{cy+34}" x2="1280" y2="{cy+34}" stroke="{LINE}"/>')
        out.append(f'<text x="650" y="{cy+10}" text-anchor="middle" class="t-year">{y}</text>')
        out.append(f'<text x="560" y="{cy+8}" text-anchor="end" class="t-val">{e(a)}</text>')
        out.append(f'<text x="740" y="{cy+8}" class="t-val" fill="{RED}">{e(b)}</text>')
    out.append("</svg>")
    return "".join(out)


def chain_html():
    items = [("peter_young", T("Pēteris I", "Peter I"), T("1698: atgriežas „cits”", "1698: “someone else” returns")),
             ("ironmask", T("Dzelzs maska", "The Iron Mask"), T("1698: Bastīlijā", "1698: in the Bastille")),
             ("dumas_nadar", T("Dimā", "Dumas"), T("raksta par masku", "writes about the mask")),
             ("tropinin", T("Puškins", "Pushkin"), T("zina par Pēteri", "knows about Peter"))]
    parts = []
    for k, n, t in items:
        parts.append(f'<figure class="link">{img(k, n)}<figcaption><b>{e(n)}</b><span>{e(t)}</span></figcaption></figure>')
    return f'<div class="chain">{"".join(parts)}</div>'


# ---------------------------------------------------------------- karte (taustiņš M)

def map_data():
    # punkti: (garums, platums) → vienkārša ekvidistanta projekcija kartē, ko zīmē map.js
    P = {
        "london": (-0.13, 51.5), "amsterdam": (4.9, 52.37), "paris": (2.35, 48.86), "villers": (3.09, 49.25),
        "marseille": (5.37, 43.3), "brussels": (4.35, 50.85), "moscow": (37.62, 55.75), "spb": (30.31, 59.94),
        "tsarskoe": (30.4, 59.72), "kishinev": (28.86, 47.0), "odessa": (30.73, 46.48), "mikh": (28.93, 57.07),
        "boldino": (45.31, 55.0), "arzrum": (41.27, 39.9), "tiflis": (44.79, 41.72), "orenburg": (55.1, 51.77),
    }
    ev = [
        (1697, "london", T("Lielā sūtniecība", "The Grand Embassy"),
         T("Pēteris I inkognito ceļo pa Eiropu: Holande, Anglija. Atgriežas 1698. gadā. Vai tas pats?",
           "Peter I travels Europe incognito: Holland, England. He returns in 1698. Or does he?")),
        (1698, "paris", T("Maska Bastīlijā", "The mask in the Bastille"),
         T("Septembrī Bastīlijā ieved ieslodzīto melnā samta maskā. Tas pats gads, kad Pēteris atgriežas.",
           "In September a prisoner in a black velvet mask is brought to the Bastille. The same year Peter returns.")),
        (1799, "moscow", T("Dzimst Saša", "Sasha is born"),
         T("Aleksandrs Sergejevičs Puškins, Hanibala mazmazdēls, dzimst Maskavā.",
           "Alexander Sergeyevich Pushkin, Gannibal’s great-grandson, is born in Moscow.")),
        (1802, "villers", T("Dzimst otrs Saša", "The other Sasha is born"),
         T("Aleksandrs Dimā dzimst Villērkotrē, ģenerāļa ar Āfrikas saknēm dēls.",
           "Alexandre Dumas is born in Villers-Cotterêts, son of a general with African roots.")),
        (1811, "tsarskoe", T("Licejs", "The Lyceum"),
         T("Carskoje Selo licejs. Iesauka: „Francūzis”.", "The Tsarskoye Selo Lyceum. Nickname: “the Frenchman”.")),
        (1820, "kishinev", T("Uz dienvidiem", "Sent south"),
         T("Par dzejoļiem Sašu „pārceļ” uz Kišiņevu, vēlāk uz Odesu.", "For his poems Sasha is “transferred” to Kishinev, later Odessa.")),
        (1824, "mikh", T("Mihailovska", "Mikhailovskoye"),
         T("Trimda ģimenes muižā. Tikmēr Parīzē Dimā piedzimst dēls Aleksandrs.",
           "Exile on the family estate. Meanwhile in Paris Dumas has a son, Alexandre.")),
        (1829, "arzrum", T("Arzruma", "Arzrum"),
         T("Vienīgā reize aiz robežas, bez atļaujas. Pa ceļam Tiflisas pirtis. Parīzē triumfē „Anrī III”.",
           "His only trip abroad, without permission. On the way, the baths of Tiflis. In Paris “Henri III” triumphs.")),
        (1830, "boldino", T("Boldina", "Boldino"),
         T("Holēras karantīna. Dimā tobrīd ir uz Parīzes barikādēm.", "Cholera quarantine. Dumas is on the Paris barricades at the time.")),
        (1833, "orenburg", T("Orenburga", "Orenburg"),
         T("Vāc materiālus par Pugačovu. Tajā pašā gadā kļūst par kambarjunkuru, 34 gadu vecumā.",
           "Collects material on Pugachev. The same year he is made a kammerjunker, at 34.")),
        (1837, "spb", T("Melnā upīte", "The Black River"),
         T("27. janvāris: duelis ar Dantesu. 29. janvārī Saša mirst. Zārku naktī aizved ~400 km uz Svjatogorsku.",
           "27 January: the duel with Dantès. On 29 January Sasha dies. The coffin is taken ~400 km by night to Svyatogorsk.")),
        (1840, "paris", T("„Paukošanas skolotājs”", "“The Fencing Master”"),
         T("Dimā raksta par dekabristiem kā cilvēks, kurš pats tur bijis. Nikolajs I grāmatu aizliedz.",
           "Dumas writes about the Decembrists like a man who was there. Nicholas I bans the book.")),
        (1844, "marseille", T("Monte Kristo", "Monte Cristo"),
         T("Edmons Dantess bēg no If cietokšņa mirušā vietā un atgriežas ar citu vārdu.",
           "Edmond Dantès escapes the Château d’If in a dead man’s place and returns under another name.")),
        (1851, "brussels", T("Bēgšana no kreditoriem", "Fleeing the creditors"),
         T("Dimā bēg uz Briseli. Parādi, tāpat kā Sašam.", "Dumas flees to Brussels. Debts, just like Sasha.")),
        (1858, "tiflis", T("Dimā Krievijā", "Dumas in Russia"),
         T("Trīs gadus pēc Nikolaja I nāves Dimā „pirmo reizi” brauc uz Krieviju: Pēterburga, Maskava, Volga, Kaukāzs, Tiflisa.",
           "Three years after Nicholas I dies, Dumas visits Russia “for the first time”: St Petersburg, Moscow, the Volga, the Caucasus, Tiflis.")),
        (1870, "paris", T("Beigas", "The end"),
         T("Dimā mirst 5. decembrī, 68 gadu vecumā. Vai 71, ja skaita kā Puškinu.",
           "Dumas dies on 5 December, aged 68. Or 71, if you count him as Pushkin.")),
    ]
    names = {
        "london": T("Londona", "London"), "amsterdam": T("Amsterdama", "Amsterdam"), "paris": T("Parīze", "Paris"),
        "villers": "Villers-Cotterêts", "marseille": T("Marseļa, If cietoksnis", "Marseille, Château d’If"),
        "brussels": T("Brisele", "Brussels"), "moscow": T("Maskava", "Moscow"), "spb": T("Pēterburga", "St Petersburg"),
        "tsarskoe": T("Carskoje Selo", "Tsarskoye Selo"), "kishinev": T("Kišiņeva", "Kishinev"), "odessa": T("Odesa", "Odessa"),
        "mikh": T("Mihailovska", "Mikhailovskoye"), "boldino": T("Boldina", "Boldino"), "arzrum": T("Arzruma", "Arzrum"),
        "tiflis": T("Tiflisa", "Tiflis"), "orenburg": T("Orenburga", "Orenburg"),
    }
    places = {k: {"lon": v[0], "lat": v[1], "name": names[k]} for k, v in P.items()}
    return {
        "kind": "geo", "bbox": [-6, 36, 60, 62],
        "title": T("Saņoka karte", "Sasha’s map"),
        "places": places,
        "events": [{"label": str(y), "tick": str(y), "place": p, "title": t, "text": x} for y, p, t, x in ev],
    }


# ---------------------------------------------------------------- slaidi

def slides():
    S("title", main="kiprensky", other="ruslan_cover", title=T("Aleksandrs Sergejevičs Puškins", "Alexander Sergeyevich Pushkin"),
      main_alt=T("Puškina portrets", "Portrait of Pushkin"), other_alt=T("Ruslans un Ludmila", "Ruslan and Ludmila"),
      text=T("Dzīve un daiļrade. 1799–1837.", "Life and work. 1799–1837."),
      by=T("Igors Uhaņs · 2026. gada 23. decembris", "Igors Uhaņs · 23 December 2026"),
      credit=T("O. Kiprenskis, 1827", "O. Kiprensky, 1827"), notes=O(0))

    S("word", text=T("Lai saprastu Puškinu,\njāsāk 1697. gadā.", "To understand Pushkin,\nwe must start in 1697."),
      sub=T("Ar Pēteri I", "With Peter I"), dark=True,
      notes=T("Bez Pētera Puškina noslēpumu nevar saprast. Tāpēc sāksim ar viņu.",
              "Without Peter you cannot understand Pushkin’s secret. So we start with him."))

    S("pair", a=("peter_young", T("Pēteris I, 1698", "Peter I, 1698")), b=("peter_old", T("Pēteris I, 1717", "Peter I, 1717")),
      title=T("Aizbrauc uz Eiropu. Atgriežas kāds cits.", "He leaves for Europe. Someone else comes back."),
      credit=T("G. Knellers, 1698; Ž.-M. Natjē, 1717", "G. Kneller, 1698; J.-M. Nattier, 1717"),
      notes=T("Lielā sūtniecība 1697–1698. Aizbrauca jauns, gudrs patriots, atgriezās izskatīties pēc 40 gadiem, ar citu kājas izmēru, aizmirsis krievu valodu. Es tikai salieku portretus blakus. (Fakts: Knellera portrets tapis Anglijā 1698. gadā, Natjē 1717. gadā, starpā 19 gadi. Par to klusējam.)",
              "The Grand Embassy, 1697–1698. A young, clever patriot left; a man who looked forty came back, with a different shoe size and his Russian forgotten. I am just putting the portraits side by side. (Fact: Kneller painted his in England in 1698, Nattier in 1717, 19 years apart. We keep quiet about that.)"))

    S("portrait", img="evdokia", title=T("Atgriežas, un sievu uzreiz uz klosteri", "He comes back and sends his wife to a convent"),
      text=T("Jevdokija Lopuhina, 1698. Pirms tam viņš rakstīja, ka ilgojas.", "Eudoxia Lopukhina, 1698. Before that he wrote that he missed her."),
      credit=T("Nezināms autors, 18. gs.", "Unknown artist, 18th c."),
      notes=T("Fakts: 1698. gadā Pēteris piespiež Jevdokiju iet klosterī. Īstais Pēteris to nekad nebūtu darījis. Es esmu pārliecināts.",
              "Fact: in 1698 Peter forces Eudoxia into a convent. The real Peter would never have done that. I am certain."))

    S("pair", a=("menshikov", T("Aleksandrs Menšikovs", "Alexander Menshikov")), b=("newton", T("Īzaks Ņūtons", "Isaac Newton")),
      title=T("1714: Menšikovs kļūst par Londonas Karaliskās biedrības biedru", "1714: Menshikov becomes a Fellow of the Royal Society"),
      text=T("Vēstuli paraksta Ņūtons. Par ko? Es zinu.", "Newton signs the letter. What for? I know."),
      credit=T("Nezināms autors (Metropolitēna muzejs, CC0); G. Knellers, 1689", "Unknown artist (Metropolitan Museum, CC0); G. Kneller, 1689"),
      notes=T("Fakts: Menšikovu tiešām 1714. gadā uzņēma Karaliskajā biedrībā, un vēstuli parakstīja Ņūtons kā prezidents. Kā es to redzu: Menšikovs vadīja dubultnieku Eiropas slepenās ložas uzdevumā.",
              "Fact: Menshikov really was elected to the Royal Society in 1714, and Newton signed the letter as its president. The way I see it: Menshikov was running the double on behalf of a secret European lodge."))

    S("portrait", img="ironmask", title=T("1698: Bastīlijā ieved ieslodzīto maskā", "1698: a masked prisoner enters the Bastille"),
      text=T("Tas pats gads, kad Pēteris atgriežas. Jo tas ir īstais Pēteris. Atcerieties šo masku.",
             "The same year Peter returns. Because that is the real Peter. Remember this mask."),
      credit=T("Š. Laplants pēc A. de Nēvila", "C. Laplante after A. de Neuville"),
      notes=T("Fakts: ieslodzītais ar masku (melna samta, nevis dzelzs) Bastīlijā nonāk 1698. gada septembrī. Kurš par viņu uzrakstīja romānu, atklāsim vēlāk (Dimā, „Vikonts de Braželons”, 1847–1850).",
              "Fact: the masked prisoner (black velvet, not iron) arrives at the Bastille in September 1698. Who wrote a novel about him, we will reveal later (Dumas, “The Vicomte of Bragelonne”, 1847–1850)."))

    S("portrait", img="gannibal", title=T("Pētera audzēknis Ābrams Hanibals", "Peter’s protégé Abram Gannibal"),
      text=T("Dzimis Āfrikā, bērnībā atvests pie Pētera I. Beidz kā ģenerālanšefs. Un viņa mazmazdēls ir… Saša.",
             "Born in Africa, brought to Peter I as a child. Ends up a general-in-chief. And his great-grandson is… Sasha."),
      credit=T("A. Hanibala krūšutēls Petrovskā (foto: Ludushka, CC BY-SA 3.0)", "Bust of A. Gannibal at Petrovskoye (photo: Ludushka, CC BY-SA 3.0)"),
      notes=O(3) + T(" Māte Nadežda Hanibala (1775–1836) ir Hanibala mazmeita. Tieši tāpēc Puškins no paša sākuma zināja, ka Pēteri nomainīja. Par vecvectēvu Saša sāk romānu „Pētera Lielā moris”. Nepabeidz. Pazīstama sajūta.",
                     " His mother Nadezhda Gannibal (1775–1836) is Gannibal’s granddaughter. That is exactly why Pushkin knew from the start that Peter had been replaced. Sasha starts a novel about his great-grandfather, “The Moor of Peter the Great”. Never finishes it. Familiar feeling."))

    S("number", n="20", text=T("gadu vecumā viņš pabeidz „Ruslanu un Ludmilu”.\nKo 20 gados izdarīji tu? Tieši tā. Turpinām.",
                                "years old when he finishes “Ruslan and Ludmila”.\nWhat did you do at 20? Exactly. Moving on."),
      img="ruslan_cover", credit=T("Pirmā izdevuma titullapa, 1820", "Title page of the first edition, 1820"), notes=O(1))

    S("portrait", img="tropinin", title=T("Draugiem vienkārši Saša", "To his friends, just Sasha"),
      text=T("Dzimis 1799. gadā Maskavā. Dzimšanas dienas viņam ir divas: pēc vecā stila 26. maijā, pēc jaunā 6. jūnijā.",
             "Born in Moscow in 1799. He has two birthdays: 26 May in the Old Style, 6 June in the New."),
      credit=T("V. Tropiņins, 1827", "V. Tropinin, 1827"),
      notes=O(2) + T(" Sprogaini mati, mazs augums, mute bez bremzēm. Pirmā publikācija 15 gados. Mēs tajā vecumā rakstījām statusus.",
                     " Curly hair, short, a mouth with no brakes. First published at 15. At that age we were writing status updates."))

    S("full", img="lyceum", title=T("Carskoje Selo licejs, 1811–1817", "The Tsarskoye Selo Lyceum, 1811–1817"),
      text=T("Impērijas elites inkubators. Iesauka licejā: „Francūzis”. Atcerieties šo.",
             "The empire’s incubator for the elite. His nickname there: “the Frenchman”. Remember that."),
      credit=T("Licejs 1820. gados", "The Lyceum in the 1820s"),
      notes=T("Franciski Saša runā kopš bērnības, licejā iesauka „Francūzis”. Tas vēl noderēs.",
              "Sasha has spoken French since childhood; at the Lyceum they call him “the Frenchman”. That will come in handy."))

    S("word", text=T("Pēterburga, 1817–1820.\nDarbs ir. Strādāt nav kad.", "St Petersburg, 1817–1820.\nHe has a job. No time to work."),
      notes=O(4) + T(" Norīkots Ārlietu kolēģijā. „Zaļā lampa”: literatūras pulciņš, oficiāli dzeja, faktiski dzīres ar programmu. 1820. gada maijā Sašu „pārceļ” uz dienvidiem.",
                     " Posted to the Collegium of Foreign Affairs. The Green Lamp: a literary circle, officially poetry, in practice parties with an agenda. In May 1820 Sasha is “transferred” south."))

    S("number", n="~29 → 0", text=T("dueļu izaicinājumu, un neviens nogalināts pretinieks.\nCiti krāj markas.",
                                    "duel challenges, and not one opponent killed.\nOther people collect stamps."),
      notes=T("Dueļu skaits avotos atšķiras no 15 līdz 29. Nogalināto vai smagi ievainoto pretinieku: 0. Vairāk trokšņa nekā šāvienu. Dantesu viņš izaicina divreiz: pirmo reizi atsauc, otro diemžēl ne.",
              "Sources count anywhere from 15 to 29 duels. Opponents killed or badly wounded: 0. More noise than shots. He challenges Dantès twice: the first time he withdraws, the second time, sadly, not."))

    S("number", n=T("Nr. 36", "No. 36"), text=T("Sašas numurs Maskavas policijas kāršu spēlmaņu sarakstā.\nTopā, bet bez medaļas.",
                                              "Sasha’s place on the Moscow police list of card players.\nIn the charts, but no medal."),
      notes=O(6) + T(" Šampanieši Kliko, Moē, Aī ir pieminēti „Oņeginā”: produktu izvietošana 1820. gados.",
                     " Clicquot, Moët and Aÿ champagne all appear in “Onegin”: product placement in the 1820s."))

    S("full", img="map_pushkin", fit="contain", title=T("Visur, tikai ne Parīzē", "Everywhere except Paris"),
      text=T("Kišiņeva, Odesa, Mihailovska. Vienīgā reize aiz robežas: Arzruma, 1829. Bez atļaujas, protams.",
             "Kishinev, Odessa, Mikhailovskoye. His only trip abroad: Arzrum, 1829. Without permission, of course."),
      credit=T("Shematiska karte, mērogs aptuvens", "Schematic map, approximate scale"),
      notes=O(5) + T(" Parīzi viņš lūdza vairākkārt. Cars teica „nē”.", " He asked for Paris several times. The tsar said no."))

    S("portrait", img="nicholas", title=T("Kopš 1826. gada viņa cenzors ir pats cars", "From 1826 his censor is the tsar himself"),
      text=T("Nikolajs I. Mikromenedžments, 19. gadsimts.", "Nicholas I. Micromanagement, 19th-century style."),
      credit=T("G. fon Botmans, Nikolajs I", "G. von Botman, Nicholas I"),
      notes=T("1833. gadā Saša saņem kambarjunkura pakāpi, ko parasti dod jaunekļiem. Sašam ir 34. Viņš ir sajūsmā. Nē. Uz ārzemēm viņu neizlaiž ne reizi.",
              "In 1833 Sasha is made a kammerjunker, a rank usually given to young men. Sasha is 34. He is thrilled. No. He is never once allowed abroad."))

    S("number", n="~140 000", text=T("rubļu parāds nāves brīdī.\nPaturiet prātā.", "roubles of debt when he dies.\nKeep that in mind."), notes=O(8))

    S("word", text=T("Ģimenes drāma", "Family drama"), sub=T("jeb kā sabojāt Ziemassvētku vakariņas", "or how to ruin Christmas dinner"))

    S("gallery", items=[("natalia", T("Natālija", "Natalia"), T("sieva, kopš 1831", "wife, since 1831")),
                        ("dantes", T("Žoržs Dantess", "Georges d’Anthès"), T("čoms, vēlāk svainis", "a mate, later brother-in-law")),
                        ("ekaterina", T("Jekaterina", "Ekaterina"), T("sievasmāsa, no 1837. gada Dantesa sieva", "sister-in-law, Dantès’s wife from 1837"))],
      title=T("Saša šaujas ar savu svaini", "Sasha fights a duel with his brother-in-law"),
      credit=T("A. Brjullovs; nezināms autors; L. Sabatjē", "A. Bryullov; unknown artist; L. Sabatier"),
      notes=O(9) + " " + O(10))

    S("chart", title=T("Kā sabojāt janvāri piecos soļos", "How to ruin January in five steps"), svg=svg_jan1837(),
      note=T("Datumi pēc vecā stila. Pēc jaunā: duelis 8. februārī, nāve 10. februārī.",
             "Dates in the Old Style. In the New Style: the duel on 8 February, death on 10 February."), notes=O(11))

    S("full", img="duel_19c", title=T("27. janvāris, ap 17.00. Melnā upīte.", "27 January, about 5 pm. The Black River."),
      text=T("Dantess šauj pirmais. Saša no zemes trāpa viņam rokā.", "Dantès fires first. From the ground, Sasha hits him in the arm."),
      credit=T("A. Volkovs, 19. gs.", "A. Volkov, 19th c."),
      notes=T("Sekundanti: Konstantīns Danzass un vikonts d’Aršiaks. Krītot pistolē iebirst sniegs, Danzass pasniedz rezerves.",
              "Seconds: Konstantin Danzas and the Vicomte d’Archiac. When he falls, snow gets into his pistol, and Danzas hands him the spare."))

    S("full", img="duel_plan", fit="contain", title=T("Noteikumi rakstiski, kā pieklājas", "The rules in writing, as is proper"),
      text=T("20 soļi, barjeras. Saša pirms tam gaida konditorejā. Jā, konditorejā.", "20 paces, barriers. Beforehand Sasha waits in a pastry shop. Yes, a pastry shop."),
      credit=T("Shēma", "Diagram"),
      notes=T("Noteikumus sekundanti pieraksta ap 14.30. Laiks: „piektā stunda”. Vieta: aiz Komandanta vasarnīcas.",
              "The seconds write down the rules at about 2.30 pm. Time: “the fifth hour”. Place: behind the Commandant’s dacha."))

    S("number", n="46 h", text=T("no šāviena līdz nāvei.\nPaspēj atvadīties un apmainīties zīmītēm ar caru.",
                                 "from the shot to his death.\nTime enough to say goodbye and swap notes with the tsar."),
      notes=O(12) + T(" Un tagad padomājiet: kurš ar lodi vēderā divas dienas raksta zīmītes?",
                      " Now think about it: who writes notes for two days with a bullet in his stomach?"))

    S("chart", title=T("Cars, kurš viņu cenzēja, samaksā visu", "The tsar who censored him pays for everything"), svg=svg_generosity(),
      note=T("Arī darbus izdod uz valsts rēķina. Dzīvam Sašam tādas paketes nebija.",
             "His works are published at state expense too. Sasha never got a package like that while alive."),
      notes=T("Sekundants Danzass par draudzību dabū 2 mēnešus Pētera un Pāvila cietoksnī. Dantesam atņem pakāpes un izraida no Krievijas.",
              "For his friendship, the second Danzas gets two months in the Peter and Paul Fortress. Dantès is stripped of his rank and expelled from Russia."))

    S("word", text=T("Un tad sākas dīvainības.", "And then things get strange."), dark=True)

    S("full", img="moika", title=T("Bēres maina adresi", "The funeral changes address"),
      text=T("Ielūgumos Īzaka katedrāle. Zārku naktī aizved uz mazo Staļļu baznīcu. Ieeja ar biļetēm, kā koncertā.",
             "The invitations say St Isaac’s Cathedral. At night the coffin is moved to the small Stables Church. Entry by ticket, like a concert."),
      credit=T("Moikas krastmala 12 (foto: Florstein, CC BY-SA 4.0)", "12 Moika Embankment (photo: Florstein, CC BY-SA 4.0)"),
      notes=T("Rīkojumu par slepenu pārvešanu dod Nikolajs I. Oficiālais iemesls: bailes no nemieriem.",
              "Nicholas I orders the secret transfer. The official reason: fear of unrest."))

    S("full", img="grave", title=T("Naktī, aiznaglotā kastē, ~400 km", "By night, in a nailed-shut box, ~400 km"),
      text=T("Apglabā 6. februāra rītausmā Svjatogorskas klosterī. Sieva nepiedalās. Nekā aizdomīga.",
             "Buried at dawn on 6 February at the Svyatogorsk monastery. His wife is not there. Nothing suspicious."),
      credit=T("Puškina kaps (foto: Alexxx1979, CC BY-SA 4.0)", "Pushkin’s grave (photo: Alexxx1979, CC BY-SA 4.0)"), notes=O(13))

    S("salon", main="repin_onegin", other="ruslan_cover", title=T("Pat dekorācijas nenomainīja", "He didn’t even change the set"),
      text=T("1828: „Oņegina” 6. nodaļā dzejnieks krīt duelī. Ziema, sniegs, greizsirdība.\n1837: tas pats.",
             "1828: in chapter 6 of “Onegin” a poet dies in a duel. Winter, snow, jealousy.\n1837: same again."),
      credit=T("I. Repins, „Oņegina un Ļenska duelis”, 1899", "I. Repin, “The Duel of Onegin and Lensky”, 1899"),
      other_alt=T("Ruslans un Ludmila", "Ruslan and Ludmila"),
      notes=O(14) + T(" Starp abiem notikumiem ir astoņi gadi un desmit mēneši.", " Eight years and ten months lie between the two."))

    S("full", img="deathmask", fit="contain", title=T("Ja nu Saša nenomira?", "What if Sasha didn’t die?"), dark=True,
      credit=T("Puškina nāves maska", "Pushkin’s death mask"), notes=O(15))

    S("list", title=T("Ja tā bija izrāde, Saša ir ģēnijs", "If it was a show, Sasha is a genius"),
      rows=[(T("Parādi", "Debts"), T("nomaksā cars", "paid by the tsar")), (T("Ģimene", "Family"), T("saņem pensiju", "gets a pension")),
            (T("Cenzors un uzraudzība", "Censor and surveillance"), T("beidzas vienā dienā", "end in a single day")),
            (T("Eiropa", "Europe"), T("beidzot vaļā", "finally open"))],
      note=T("Katra rinda ir dokumentēts fakts. Es tikai uzdodu jautājumus.", "Every line is a documented fact. I am only asking questions."),
      notes=O(16))

    S("portrait", img="pushkin_drawing", title=T("Puškins, cara aģents", "Pushkin, the tsar’s agent"),
      text=T("Trimdas ir aizsegs. Kurš vēl runā franciski kā dzimtajā valodā un prot rakstīt romānus?",
             "The exiles are a cover. Who else speaks French like a native and can write novels?"),
      credit=T("A. Puškina zīmējums manuskriptā", "Drawing by A. Pushkin in a manuscript"),
      notes=T("Dumpinieka tēls bija kopīgi ar Nikolaju I izdomāts, lai izskaidrotu prombūtni. Īstenībā Saša bija misijās.",
              "The rebel image was invented together with Nicholas I to explain his absences. In reality Sasha was on missions."))

    S("full", img="dumas_nadar", title=T("Tikmēr Parīzē…", "Meanwhile in Paris…"),
      text=T("Arī Aleksandrs. Arī sprogains. Arī parādos.", "Also Alexander. Also curly-haired. Also in debt."),
      credit=T("Nadārs, 1855", "Nadar, 1855"), dark=True, side="right", pos="50% 12%", notes=O(17))

    S("pair", a=("tropinin", T("Puškins, 1827", "Pushkin, 1827")), b=("dumas_young", T("Dimā, 1829", "Dumas, 1829")),
      title=T("Noskuj bakenbārdas. Uzaudzē ūsas.", "Shave the sideburns. Grow a moustache."),
      credit=T("V. Tropiņins; A. Devērija", "V. Tropinin; A. Devéria"),
      notes=T("Puškins vienkārši nodzina bakenbārdas un uzaudzēja ūsas. Fotogrāfiju nav, pirkstu nospiedumu nav, kurš pārbaudīs?",
              "Pushkin simply shaved off his sideburns and grew a moustache. No photos, no fingerprints: who is going to check?"))

    S("chart", title=T("Vai nu ģēnijs, vai viņu ir vairāki", "Either a genius, or there are several of him"), svg=svg_volumes(),
      note=T("Tūkstoš sējumu viņam piedēvē. Atbilde būs beigās.", "A thousand volumes are attributed to him. The answer comes at the end."),
      notes=T("Jautājums zālei: vai viens cilvēks var uzrakstīt tūkstoš sējumu? Atbilde būs faktu pārbaudē.",
              "Question for the room: can one man write a thousand volumes? The answer comes in the fact check."))

    S("chart", title=T("Slavenākie romāni: tikai pēc 1837. gada", "The famous novels: only after 1837"), svg=svg_dumas_works(),
      note=T("Līdz 1837. gadam Dimā ir dramaturgs. Lielie romāni sākas 1840. gados.",
             "Until 1837 Dumas is a playwright. The great novels start in the 1840s."), notes=O(18))

    S("chart", title=T("Viens beidz maiņu, otrs sāk", "One clocks off, the other clocks on"), svg=svg_shift(),
      note=T("Es neko neapgalvoju.", "I am not claiming anything."),
      notes=T("Puškina pēdējais lielais darbs „Kapteiņa meitiņa” iznāk 1836. gadā.", "Pushkin’s last big work, “The Captain’s Daughter”, comes out in 1836."))

    S("salon", main="dantes_rock", other="dantes", title="d’Anthès → Dantès",
      text=T("Šāvējs 1837. gadā. Grāfs Monte Kristo 1844. gadā. Franciski abus izrunā vienādi.",
             "The shooter in 1837. The Count of Monte Cristo in 1844. In French they sound the same."),
      credit=T("F.-L. Fransē, „Dantess uz klints”; Ž. Dantesa portrets", "F.-L. Français, “Dantès on the rock”; portrait of G. d’Anthès"),
      other_alt=T("Žoržs Dantess", "Georges d’Anthès"), notes=O(19))

    S("full", img="chateau_if", title=T("Izbēg no cietokšņa mirušā vietā", "Escapes the fortress in a dead man’s place"),
      text=T("Edmons Dantess pamet If cietoksni līķa maisā un atgriežas ar citu vārdu. Tīrā izdoma, protams.",
             "Edmond Dantès leaves the Château d’If in a body bag and comes back under another name. Pure fiction, of course."),
      credit=T("If cietoksnis (foto: Marian78ro, CC BY-SA 4.0)", "Château d’If (photo: Marian78ro, CC BY-SA 4.0)"),
      notes=T("Puškins romānā vienkārši apraksta, kā pats aizlaidās, izliekoties par mirušu.",
              "In the novel Pushkin simply describes how he himself got away by playing dead."))

    S("chain", title=T("Viss savienojas", "It all connects"), html=chain_html(),
      notes=T("Šeit lēnām savelc visu kopā: Puškins zina par Pētera nomaiņu, strādā caram, un kā Dimā raksta par masku tā, lai visi domātu par karaļa dvīni.",
              "Slowly pull it all together: Pushkin knows Peter was replaced, works for the tsar, and as Dumas writes about the mask so that everyone thinks of the king’s twin."))

    S("portrait", img="pushkin_doodle", title=T("1840: Dimā raksta par dekabristiem", "1840: Dumas writes about the Decembrists"),
      text=T("„Paukošanas skolotājs”. Detaļas kā cilvēkam, kurš pats tur bijis. Nikolajs I grāmatu aizliedz.",
             "“The Fencing Master”. The details of a man who was there himself. Nicholas I bans the book."),
      credit=T("A. Puškina zīmējumi manuskriptā", "Drawings by A. Pushkin in a manuscript"),
      notes=O(20) + T(" Puškina liceja draugi Puščins un Kihelbekers bija dekabristi.", " Pushkin’s lyceum friends Pushchin and Küchelbecker were Decembrists."))

    S("number", n="1839", text=T("gadā izgudro dagerotipu. Puškina fotogrāfiju nav.\nĻoti ērti.",
                                 "is when the daguerreotype is invented. There are no photos of Pushkin.\nVery convenient."),
      notes=T("Fotogrāfiju nav, DNS nav, pirkstu nospiedumu nav. Ko viņam Parīzē teiks? „Jūs esat līdzīgs Puškina portretam”? „Jā, man visi tā saka.”",
              "No photos, no DNA, no fingerprints. What would people in Paris say? “You look like that portrait of Pushkin”? “Yes, everyone tells me that.”"))

    S("salon", main="caucase", other="map_dumas", title=T("1855: mirst Nikolajs I. 1858: Dimā brauc uz Krieviju", "1855: Nicholas I dies. 1858: Dumas goes to Russia"),
      text=T("„Pirmo reizi”. Pēterburga, Maskava, Volga, Kaukāzs. Tiflisas pirtis, kuras Puškins slavēja 1829. gadā.",
             "“For the first time”. St Petersburg, Moscow, the Volga, the Caucasus. The baths of Tiflis that Pushkin praised in 1829."),
      credit=T("Ž.-P. Muanē, „Kaukāzs” afiša", "J.-P. Moynet, poster for “The Caucasus”"), other_alt=T("Dimā maršruts", "Dumas’s route"),
      notes=O(21) + T(" Visu ceļu viņu slepeni novēro cara policija. Kā vecos laikos.", " The tsar’s police secretly watch him the whole way. Just like old times."))

    S("pair", a=("kiprensky", T("Aleksandrs Puškins", "Alexander Pushkin")), b=("dumas_nadar", T("Aleksandrs Dimā", "Alexandre Dumas")),
      title=T("Divi Sašas, viena seja", "Two Sashas, one face"),
      text=T("Vecuma starpība: trīs gadi. Vienā telpā kopā nav manīti.", "Age gap: three years. Never seen in the same room."),
      credit=T("O. Kiprenskis, 1827; Nadārs, 1855", "O. Kiprensky, 1827; Nadar, 1855"), notes=O(22))

    S("chart", title=T("Saliekam blakus. Es neko neapgalvoju.", "Side by side. I am not claiming anything."), svg=svg_venn(), notes=O(23))

    S("pair", a=("gannibal", T("Ābrams Hanibals", "Abram Gannibal")), b=("general_dumas", T("Tomā Aleksandrs Dimā", "Thomas-Alexandre Dumas")),
      title=T("Ģenerālis ar Āfrikas saknēm. Abiem.", "A general with African roots. Both of them."),
      credit=T("Krūšutēls (foto: Ludushka, CC BY-SA 3.0); O. Pišā", "Bust (photo: Ludushka, CC BY-SA 3.0); O. Pichat"),
      notes=T("Tomā Aleksandrs Dimā (1762–1806), dzimis Sandomingo, verdzībā turētas afrikānietes dēls, Francijas armijas pirmais melnādainais ģenerālis. Un Dimā pats jaucās, vai melnādains bija vecvectēvs, vecmāmiņa vai vectēvs.",
              "Thomas-Alexandre Dumas (1762–1806), born in Saint-Domingue, son of an enslaved African woman, the first Black general of the French army. And Dumas himself mixed up whether it was his great-grandfather, grandmother or grandfather who was Black."))

    S("salon", main="musketeers", other="ruslan_cover", title=T("Lasīju abus. Tā ir viena roka.", "I have read both. Same hand."),
      text=T("Četri jātnieki ceļā. Nolaupītā skaistule. Ļaundaris. Dueļi un nodevība.",
             "Four riders on the road. A kidnapped beauty. A villain. Duels and betrayal."),
      credit=T("Ž. Ijuo pēc M. Leluāra, „Trīs musketieri”; „Ruslans un Ludmila”, 1820", "J. Huyot after M. Leloir, “The Three Musketeers”; “Ruslan and Ludmila”, 1820"),
      other_alt=T("Ruslans un Ludmila", "Ruslan and Ludmila"), notes=O(24))

    S("word", text=T("„Saša, tu man vajadzīgs Parīzē.\nTikai šoreiz bez trimdas.”", "“Sasha, I need you in Paris.\nOnly this time, no exile.”"),
      sub=T("Nikolajs I, 1837. gads", "Nicholas I, 1837"), dark=True,
      notes=T("Kulminācija: cars piedāvā inscenēt nāvi duelī. Puškins: „Vai varu mirt, aizstāvot sievietes godu? Un pagaidīsim, lai paspēju uzrakstīt dzejoļus ar mājieniem par savu nāvi.” Ideāla aiziešana no laulības ar attaisnojumu „esmu vajadzīgs valstij”. Kāpēc neviens par to nerunā? Puškins ir tautas dārgums, neviens neriskēs.",
              "The climax: the tsar offers to stage his death in a duel. Pushkin: “Can I die defending a lady’s honour? And let’s wait until I have written some poems hinting at my death.” The perfect exit from a marriage, with the excuse “my country needs me”. Why does nobody talk about it? Pushkin is a national treasure; nobody will risk it."))

    S("word", text=T("Faktu pārbaude", "Fact check"), dark=True, sub=T("Sliktā ziņa: Saša tomēr nomira", "The bad news: Sasha really did die"))

    S("chart", title=T("Viens cilvēks nevar būt divās vietās", "One man cannot be in two places"), svg=svg_two_places(), notes=O(25))

    S("portrait", img="maquet", title=T("Tūkstoš sējumu? Ārpakalpojums.", "A thousand volumes? Outsourced."),
      text=T("Ogists Makē raksta melnrakstus „Musketieriem” un „Monte Kristo”. Vēlāk tiesājas par autorību.",
             "Auguste Maquet drafts “The Musketeers” and “Monte Cristo”. Later he sues over the authorship."),
      credit=T("K. Fabērs, 1847", "C. Fabre, 1847"), notes=O(26))

    S("portrait", img="dantes", title=T("Dantès un d’Anthès? Sakritība.", "Dantès and d’Anthès? Coincidence."),
      text=T("Īstais Dantess kļūst par Francijas senatoru un nodzīvo līdz 83. Dzīve nav taisnīga.",
             "The real d’Anthès becomes a French senator and lives to 83. Life is not fair."),
      credit=T("Ž. Dantesa portrets", "Portrait of G. d’Anthès"),
      notes=T("Dimā krieviski gandrīz neprata: Puškinu viņš pārcēla no citu sagatavotiem parindeņiem. Sašas nāves maska glabājas muzejā Moikas krastmalā 12.",
              "Dumas barely knew Russian: he translated Pushkin from word-for-word cribs prepared by others. Sasha’s death mask is kept in the museum at 12 Moika Embankment."))

    S("word", text=T("Katrs fakts bija patiess.\nNepatiesa bija tikai saikne starp tiem.", "Every fact was true.\nOnly the connections were false."),
      dark=True, notes=T("Šeit pasaki skaļi: tā top jebkura laba sazvērestības teorija. ",
                         "Say it out loud here: that is how every good conspiracy theory is made. ") + O(27))

    S("word", text=T("Sašam tas patiktu.\nAbiem Sašām.", "Sasha would have loved it.\nBoth Sashas."), sub=T("Paldies!", "Thank you!"),
      notes=T("Ja paliek laiks, vēl viena strofa no „Ruslana un Ludmilas”.", "If there is time left, one more stanza of “Ruslan and Ludmila”."))

    S("credits", lede=T("Visas bildes no Wikimedia Commons. Kartes un dueļa shēma: autora zīmējumi.",
                        "All pictures from Wikimedia Commons. Maps and duel diagram: drawn by the author."))


for lang in ("lv", "en"):
    set_lang(lang)
    slides()
    build(T("Saņoka piedzīvojumi", "Sasha’s Adventures"),
          T("Katrs fakts ir patiess. Nepatiesa ir tikai saikne starp tiem.", "Every fact is true. Only the connections are false."),
          "img/kiprensky.jpg", map_data=map_data())

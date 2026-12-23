#!/usr/bin/env python3
"""„Kur pazuda laiks?”: Azerotas rasu sociālantropomorfoloģisks pētījums.

Palaid: python3 scripts/laiks.py  →  laiks/index.html
Datumi: Warcraft wiki laika līnija (pēc „World of Warcraft: Chronicle”), gadi skaitīti no Tumšā portāla (gads 0).
World of Warcraft (Classic) notiek 25. gadā pēc portāla.
"""
from deck import *  # noqa: F401,F403

init("laiks")

# tumšās tēmas krāsas grafikiem
TXT, BG, GOLDC, MUTC, LINEC = "#EFE6D2", "#14110D", "#D4A24C", "#A3967C", "#3A3226"
RACE = {
    "troll": "#4FA3A0", "nelf": "#8E7CD8", "human": "#C9B8A0", "tauren": "#A8774A", "helf": "#E0C065",
    "gnome": "#D58AC0", "dwarf": "#B07A4F", "orc": "#C2483B", "forsaken": "#8C8C8C",
}


def svg_scale():
    rows = [("Troļļi", -20055, "troll", "~20 000 gadu"),
            ("Naktselfi", -15000, "nelf", "~15 000"),
            ("Cilvēki (vrykul pēcteči)", -15000, "human", "~15 000"),
            ("Taureni (yaungol pēcteči)", -12000, "tauren", "~12 000"),
            ("Augstie elfi Kel'Talasā", -6800, "helf", "6 800"),
            ("Gnomi", -3000, "gnome", "3 000"),
            ("Rūķi", -2500, "dwarf", "2 500"),
            ("Orki", 0, "orc", "25 gadi"),
            ("Pamestie", 22, "forsaken", "3 gadi")]
    x0, x1 = 330, 1250
    x = lambda yr: x0 + (yr + 20100) / (25 + 20100) * (x1 - x0)
    out = ['<svg viewBox="0 0 1300 560" role="img" aria-label="Cik ilgi katra rasa dzīvo Azerotā">']
    for yr, lab in [(-20000, "20 000 g. pirms portāla"), (-10000, "10 000"), (0, "portāls")]:
        out.append(f'<line x1="{x(yr):.0f}" y1="10" x2="{x(yr):.0f}" y2="500" stroke="{LINEC}" stroke-width="1.5"/>')
        anchor = "end" if yr == 0 else "middle" if yr != -20000 else "start"
        out.append(f'<text x="{x(yr):.0f}" y="535" text-anchor="{anchor}" class="t-axis">{lab}</text>')
    for i, (lab, start, key, txt) in enumerate(rows):
        y = 18 + i * 54
        w = max(3, x(25) - x(start))
        col = RACE[key]
        out.append(f'<text x="{x0-20}" y="{y+29}" text-anchor="end" class="t-lab" style="font-size:25px">{lab}</text>')
        out.append(f'<rect x="{x(25)-w:.1f}" y="{y+6}" width="{w:.1f}" height="34" fill="{col}"/>')
        if w > 200:
            out.append(f'<text x="{x(start)+14:.0f}" y="{y+31}" class="t-small" fill="{BG}" style="font-weight:600">{txt}</text>')
        else:
            out.append(f'<text x="{x(25)-w-12:.0f}" y="{y+31}" text-anchor="end" class="t-small" fill="{col}" style="font-weight:600">{txt}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_recent():
    # (gads, teksts, augšā?, līmenis, enkurs)
    ev = [(0, "Tumšais portāls: orki ierodas", True, 1, "start"), (6, "Portālu iznīcina", False, 1, "middle"),
          (8, "Orki internēšanas nometnēs", True, 1, "middle"), (17, "Trals izlaužas", False, 1, "middle"),
          (20, "Trešais karš; asinselfi", True, 1, "end"), (22, "Pamestie", False, 1, "end"),
          (23, "Orgrimmara", True, 2, "start"), (25, "World of Warcraft: mēs esam šeit", False, 2, "end")]
    x = lambda yr: 70 + yr / 25 * 1150
    base = 270
    out = ['<svg viewBox="0 0 1300 540" role="img" aria-label="Pēdējie 25 gadi Azerotā">',
           f'<line x1="40" y1="{base}" x2="1260" y2="{base}" stroke="{TXT}" stroke-width="3"/>']
    for yr in range(0, 26, 5):
        out.append(f'<text x="{x(yr):.0f}" y="{base+44}" text-anchor="middle" class="t-axis">{yr}. g.</text>')
    for i, (yr, t, up, lvl, anchor) in enumerate(ev):
        last = yr == 25
        col = GOLDC if last else RACE["orc"] if i < 4 else TXT
        lines = wrap(t, 20)
        if up:
            ytxt = base - 60 - (lvl - 1) * 110
            ys = [ytxt - (len(lines) - 1 - j) * 30 for j in range(len(lines))]
            y_line_end = ytxt + 12
        else:
            ytxt = base + 100 + (lvl - 1) * 90
            ys = [ytxt + j * 30 for j in range(len(lines))]
            y_line_end = ytxt - 26
        out.append(f'<line x1="{x(yr):.0f}" y1="{base}" x2="{x(yr):.0f}" y2="{y_line_end}" stroke="{LINEC}" stroke-width="2"/>')
        out.append(f'<circle cx="{x(yr):.0f}" cy="{base}" r="{15 if last else 10}" fill="{col}"/>')
        dx = {"start": -6, "end": 6, "middle": 0}[anchor]
        for yy, l in zip(ys, lines):
            out.append(f'<text x="{x(yr)+dx:.0f}" y="{yy}" text-anchor="{anchor}" class="t-small" fill="{col}">{e(l)}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_tree():
    nodes = {
        "troll": (650, 40, "Troļļi", "~20 000 BDP", "troll"),
        "zand": (150, 190, "Zandalari", "Zuldazara", "troll"),
        "guru": (420, 190, "Gurubaši, Amani", "džungļi, meži", "troll"),
        "dark": (880, 190, "Tumšie troļļi", "Kalimdora", "troll"),
        "nelf": (880, 330, "Naktselfi", "~15 000 BDP", "nelf"),
        "high": (880, 470, "Augstie elfi", "7 300 BDP trimda", "helf"),
        "blood": (880, 610, "Asinselfi", "20. g. pēc portāla", "orc"),
        "dark2": (1170, 330, "Tumšie troļļi", "palika mājās", "troll"),
    }
    edges = [("troll", "zand"), ("troll", "guru"), ("troll", "dark"), ("dark", "nelf"), ("dark", "dark2"),
             ("nelf", "high"), ("high", "blood")]
    out = ['<svg viewBox="0 0 1300 680" role="img" aria-label="Troļļu ciltskoks: no troļļiem līdz asinselfiem">']
    for a, b in edges:
        xa, ya = nodes[a][:2]
        xb, yb = nodes[b][:2]
        out.append(f'<path d="M{xa},{ya+34} C{xa},{(ya+yb)/2+10} {xb},{(ya+yb)/2-10} {xb},{yb-34}" fill="none" stroke="{MUTC}" stroke-width="2"/>')
    for k, (cx, cy, name, sub, col) in nodes.items():
        c = RACE[col]
        out.append(f'<rect x="{cx-135}" y="{cy-34}" width="270" height="68" rx="6" fill="{BG}" stroke="{c}" stroke-width="3"/>')
        out.append(f'<text x="{cx}" y="{cy-2}" text-anchor="middle" class="t-lab" style="font-size:26px" fill="{c}">{e(name)}</text>')
        out.append(f'<text x="{cx}" y="{cy+24}" text-anchor="middle" class="t-axis" style="font-size:19px">{e(sub)}</text>')
    out.append(f'<text x="420" y="330" text-anchor="middle" class="t-small" fill="{MUTC}">Troļļi un elfi: ienaidnieki</text>')
    out.append(f'<text x="420" y="362" text-anchor="middle" class="t-small" fill="{MUTC}">jau 6 800 gadus.</text>')
    out.append(f'<text x="420" y="394" text-anchor="middle" class="t-small" fill="{GOLDC}">Radi. Neviens nav pateicis.</text>')
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- slaidi

S("title", main="zandalari_troll", other="kalimdor_landmass", title="Kur pazuda laiks?",
  text="Azerotas rasu sociālantropomorfoloģisks pētījums", by="Igors Uhaņs · World of Warcraft Forever LV",
  credit="Zandalari troll; Kalimdora pirms Šķelšanās (© Blizzard Entertainment)",
  notes="Akadēmisks tonis, nopietna seja. Šis ir zinātnisks referāts. Visi gadi skaitīti no Tumšā portāla atvēršanas (gads 0). Mūsu serveris dzīvo 25. gadā pēc portāla.")

S("word", text="Kurš Azerotā dzīvo visilgāk?", sub="Pareizā atbilde dažus no jums nepriecēs.",
  notes="Pajautā zālei. Ļauj minēt: elfi? cilvēki? rūķi? Visi kļūdās.")

S("number", n="~20 000", text="gadu pirms Tumšā portāla troļļi jau būvē apmetnes Kalimdorā.\nPirmie. Pirms visiem.",
  img="troll", credit="Troll (© Blizzard Entertainment)",
  notes="Avots: Warcraft wiki laika līnija, ap 20 055 BDP: troļļi veido pirmās apmetnes Kalimdoras ziemeļos, lielākas pilsētas dienvidos. BDP = gadi pirms portāla.")

S("full", img="zuldazar", title="16 000 BDP: Zul impērija",
  text="Zandalari uz Zuldazaras nogāzēm. Pirmā lielā civilizācija. Kaimiņos tikai milzu kukaiņi.",
  credit="Zuldazar (© Blizzard Entertainment)",
  notes="Troļļi karo ar aqir, kukaiņu impēriju Azj'Aqir, un uzvar. Izdzīvojušie aqir aizbēg un izveido Ahn'Qiraj un Azjol-Nerub. Jā, to pašu Ahn'Qiraj, ko jūs reidojat. Troļļi tos izdzina pirmie.")

S("gallery", items=[("zandalari_empire", "Zandalari", "priesteri, Zuldazara"), ("gurubashi_empire", "Gurubaši", "džungļi, Stranglthorna"),
                    ("amani_empire", "Amani", "meži, Zul'Amana")],
  title="Trīs impērijas, viena tauta", credit="Cilšu ģerboņi (© Blizzard Entertainment)", fit="contain",
  notes="Amani dibina Zul'Amanu vietā, kur nogalināja C'Thrax Kith'ix. Troļļi ir vienīgie, kas Azerotu pārvalda vēl pirms elfiem.")

S("chart", title="Kas cik ilgi te dzīvo", svg=svg_scale(),
  note="Gadi līdz World of Warcraft (25. gads pēc portāla). Orku svītriņa ir tik šaura, ka to nevar redzēt.",
  notes="Šis ir galvenais grafiks. Parādi ar pirkstu labo apakšējo stūri: orki. 25 gadi no ~20 000. Tie ir 0,12 procenti.")

S("word", text="Bet tad viena cilts aizgāja.", sub="Uz ziemeļiem. Pie ezera.", dark=True)

S("full", img="dark_troll", fit="contain", title="Tumšie troļļi pie Mūžības akas",
  text="~15 000 BDP viena tumšo troļļu cilts apmetas krastā. Akas ūdens ir… specifisks.",
  credit="Kalimdora, karte no „World of Warcraft: Chronicle” (© Blizzard Entertainment)",
  notes="Fakts: tumšo troļļu cilts migrē uz Kalimdoras centru un apmetas pie Mūžības akas (Well of Eternity). Paaudžu laikā akas arkānā enerģija viņus pārveido.")

S("full", img="well_of_eternity", title="Paaudzēs maģija viņus pārveido",
  text="Gudrāki, garāki, violeti. Sevi sauc par kaldorei, Zvaigžņu bērniem. Par troļļiem vairs nerunā.",
  credit="Zin-Azshari un Mūžības aka (© Blizzard Entertainment)",
  notes="Kaldorei = naktselfi. Sociālantropomorfoloģiski: klasiska augšupēja mobilitāte. Pārceļas uz labāku rajonu un izliekas, ka laukos nekad nav dzīvojuši.")

S("pair", a=("jungle_troll", "Troll"), b=("night_elf", "Naktselfi"),
  title="Atrodi piecas atšķirības", text="Ausis: paliek. Ilkņi: pazūd. Augstprātība: parādās.",
  credit="Jungle troll; Malfurion, Tyrande, Illidan (© Blizzard Entertainment)",
  notes="Ļauj zālei paskatīties. Garas ausis, violeta āda, nakts dzīvesveids. Pirms 15 000 gadiem tie bija viens un tas pats ģimenes galds.")

S("list", title="Antropomorfoloģiskais salīdzinājums",
  rows=[("Ausis", "garas → garas"), ("Āda", "tumši violeta → violeta"), ("Ilkņi", "ir → nav"),
        ("Dzīvo", "naktīs → naktīs (pat nosaukumā)"), ("Attieksme pret troļļiem", "→ „kas tie tādi?”")],
  note="Pa kreisi tumšie troļļi, pa labi naktselfi. Secinājums atstāts klausītāju ziņā.",
  notes="Nopietna seja. Tu esi zinātnieks. Pēdējā rinda ir vienīgais, kas mainījies.")

S("full", img="great_sundering", title="10 000 BDP: Šķelšanās",
  text="Elfu karaliene pārspīlē ar maģiju. Aka uzsprāgst, 80% Kalimdoras nogrimst.",
  credit="Great Sundering (© Blizzard Entertainment)",
  notes="Senču karš (War of the Ancients): Azšara un augstdzimušie ielaiž Degošo leģionu. Malfurions iznīcina aku, kontinents saplīst. Troļļu impērijas tikmēr turpina dzīvot savu dzīvi.")

S("portrait", img="queen_azshara", title="Karaliene Azšara",
  text="Elfu karaliene, kas nogremdēja kontinentu. Ģimenes pasākumos par viņu nerunā.",
  credit="Queen Azshara (© Blizzard Entertainment)",
  notes="Pēc Šķelšanās Azšara un viņas sekotāji nogrimst un kļūst par nagām. Vēl viena pārbūve.")

S("portrait", img="highborne", title="7 300 BDP: augstdzimušos izraida",
  text="Par maģiju. Viņi kuģo uz austrumiem un pa ceļam zaudē violeto krāsu.",
  credit="Highborne sorcerer (© Blizzard Entertainment)",
  notes="Fakts no laika līnijas: augstdzimušie tiek izraidīti no Kalimdoras par arkānās maģijas lietošanu, kuģo uz Austrumu karalistēm, un viņu āda sāk zaudēt violeto toni.")

S("full", img="quel_thalas", title="6 800 BDP: Kel'Talasa",
  text="Augstie elfi apmetas ziemeļos. Tieši Amani troļļu mežos. Ļoti neveikli.",
  credit="Quel'Thalas (© Blizzard Entertainment)",
  notes="Elfi dibina Kel'Talasas karalisti un sāk saukties par augstajiem elfiem. Zeme gan jau ir aizņemta: tur dzīvo Amani meža troļļi. Sākas tūkstošiem gadu ilgs kaimiņu strīds.")

S("pair", a=("forest_troll", "Meža troll"), b=("high_elf", "Augstā elfe"),
  title="Kaimiņi. Asinsradinieki. Nesarunājas.",
  text="Troļļi ienīst elfus jau 6 800 gadus. Neviens viņiem nav pateicis, ka viņi ir radi.",
  credit="Forest troll; Ranger-General Sylvanas (© Blizzard Entertainment)",
  notes="Šis ir sociālantropomorfoloģijas kodols: brālēni, kuri nezina, ka ir brālēni.")

S("full", img="zul_aman", title="2 800 BDP: Troļļu kari",
  text="Elfi un cilvēki kopā pret Amani. Par palīdzību elfi māca cilvēkiem maģiju.",
  credit="Zul'Aman (© Blizzard Entertainment)",
  notes="Fakts: Aratoras cilvēki palīdz Kel'Talasas elfiem sakaut Amani troļļus, un elfi par to sāk mācīt cilvēkiem arkāno maģiju. No tā vēlāk izaug Dalarāna un visas cilvēku nepatikšanas ar dēmoniem.")

S("portrait", img="blood_elf", title="Pirms ~5 gadiem: asinselfi",
  text="Kael'tass pārdēvē augstos elfus par asinselfiem. Rebrendings numur trīs.",
  credit="Blood elves (© Blizzard Entertainment)",
  notes="Trešā kara laikā (20. gads pēc portāla) Kael'tass atgriežas Sudrabmēnesī un pārdēvē tautu par asinselfiem par godu kritušajiem. Ceļš: troļļi → naktselfi → augstie elfi → asinselfi. Trīs vārdu maiņas, viena ģimene.")

S("chart", title="Troļļu ciltskoks (saīsināts)", svg=svg_tree(),
  note="Visi elfi Azerotā ir troļļu pēcteči.",
  notes="Apstājies uz šī slaida. Ļauj tam iesūkties.")

S("word", text="Un pārējie?", sub="Arī pārbūvēti.", dark=True)

S("pair", a=("vrykul", "Vrykul"), b=("human", "Cilvēks"),
  title="Cilvēki: saraukušies vrykul",
  text="~15 000 BDP Miesas lāsts. Bērni piedzimst mazi un vāji. Tagad: Stormvinda.",
  credit="Victorious Vrykul; Cariel Roame (© Blizzard Entertainment)",
  notes="Fakts: Miesas lāsts skar Dragonflayer vrykul, viņu pēcnācēji piedzimst sīki un vāji, un to pēctečus vēlāk sauc par cilvēkiem.")

S("pair", a=("yaungol", "Yaungol"), b=("tauren", "Taurens"),
  title="Taureni: yaungol, kas pārcēlās",
  text="~12 000 BDP centrālajā Kalimdorā. Ragi palika.",
  credit="Yaungol; Cairne (© Blizzard Entertainment)",
  notes="Laika līnija: ap 12 200–12 000 BDP yaungol klejo pa centrālo Kalimdoru Cenāriusa vadībā; vēlāk no viņiem izveidojas taureni.")

S("pair", a=("earthen", "Earthen"), b=("dwarf", "Rūķis"),
  title="Rūķi: akmens, kas kļuva par miesu",
  text="2 500 BDP pamostas Uldamanā. Dzer joprojām kā akmens.",
  credit="Earthen statue; Kurdran (© Blizzard Entertainment)",
  notes="Rūķi ir titānu radīto earthen pēcteči, kurus pārveidoja Miesas lāsts. Pamostas Uldamanā un dibina Haz Modanu un Dzelzskalvi (Ironforge).")

S("pair", a=("mechagnome", "Mehagnoms"), b=("gnome", "Gnoms"),
  title="Gnomi: roboti, kas aizmirsa",
  text="3 000 BDP Miesas lāsts. Aiziet uz Dun Morogu un aizmirst, kas viņi bija.",
  credit="Mimiron; Muck Plumber (© Blizzard Entertainment)",
  notes="Fakts: Miesas lāsts skar Uldamanas mehagnomus, tie kļūst par gnomiem, aiziet uz Dun Morogu un aizmirst savu izcelsmi.")

S("word", text="Un tagad orki.", dark=True,
  notes="Pauze. Zālē ir orki. Skaties viņiem acīs.")

S("full", img="dark_portal", title="Gads 0: Tumšais portāls", side="right",
  text="Orki ierodas no Draenoras. Šeit sākas visa gadu skaitīšana.",
  credit="Dark Portal, Glenn Rane (© Blizzard Entertainment)",
  notes="Gadi Warcraft vēsturē tiek skaitīti tieši no portāla atvēršanas: BDP (pirms) un ADP (pēc). Pat kalendārs griežas ap iebraucējiem.")

S("number", n="25", text="gadi. Tik ilgi orki ir Azerotā.\nTroļļi te ir ~20 000.",
  img="thrall", credit="Thrall (© Blizzard Entertainment)",
  notes="25 no 20 000 ir 0,12 procenti. Arī Draenorā orki parādās tikai ap 800 BDP, kad troļļiem jau ir 19 000 gadu vēsture.")

S("full", img="orgrimmar", title="Orgrimmara: ~2 gadi",
  text="Dibināta 23. gadā pēc portāla. Jaunāka par jūsu telefonu.",
  credit="Orgrimmar (© Blizzard Entertainment)",
  notes="Fakts: orki nodibina pastāvīgu apmetni Durotarā un galvaspilsētu nosauc Orgrima Doomhammer vārdā 23. gadā pēc portāla. World of Warcraft sākas 25. gadā.")

S("portrait", img="forsaken", title="Pamestie: ~3 gadi",
  text="Silvāna tos atbrīvo 22. gadā pēc portāla. Juridiski: mazuļi.",
  credit="Mistress of Mixtures (© Blizzard Entertainment)",
  notes="Pēc Trešā kara Silvāna Vindrunnere atbrīvo daļu nemirušo no Ķēniņa Liča varas, un tā rodas Pamestie (Forsaken). 23. gadā viņi pievienojas Hordei.")

S("chart", title="Pēdējie 25 gadi", svg=svg_recent(),
  note="Viss, ko orki Azerotā piedzīvojuši, ietilpst vienā cilvēka mūžā.",
  notes="Trals izlaužas no internēšanas nometnes laikā starp 15. un 18. gadu pēc portāla.")

S("list", title="Secinājumi",
  rows=[("Troļļi", "vietējie, ~20 000 gadu"), ("Elfi", "troļļi, kas pārcēlās"),
        ("Cilvēki, taureni, rūķi, gnomi", "pārbūvēti"), ("Orki", "iebraucēji, 25 gadi"), ("Pamestie", "~3 gadi")],
  note="Hordē vienīgie pamatiedzīvotāji ir troļļi.",
  notes="Lasīt lēnām, kā zinātniskās konferences noslēgumā.")

S("full", img="echo_isles", title="Darkspear, jūs esat mājās.",
  text="Visi pārējie tikai atbrauca.", credit="Echo Isles (© Blizzard Entertainment)", dark=True)

S("word", text="Tātad, kur pazuda laiks?", sub="Troļļi to pavadīja Azerotā. Pārējie vēl tikai iekārtojas.",
  notes="Paldies. Jautājumi? Orki var jautāt pēdējie.")

S("credits", lede="Visas bildes: © Blizzard Entertainment, ņemtas no warcraft.wiki.gg un izmantotas privātam vakaram. "
                  "Datumi: Warcraft wiki laika līnija (pēc „World of Warcraft: Chronicle”). Grafiki: autora.")

build("Kur pazuda laiks?", "Azerotas rasu sociālantropomorfoloģisks pētījums.", "img/zandalari_troll.jpg", theme="azeroth")

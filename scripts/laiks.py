#!/usr/bin/env python3
"""„Kur pazuda laiks?” / “Where Did the Time Go?”: Azerotas rasu sociālantropomorfoloģisks pētījums.

Palaid: python3 scripts/laiks.py  →  laiks/index.html (LV) un laiks/en.html (EN)
Datumi: Warcraft wiki laika līnija (pēc „World of Warcraft: Chronicle”), gadi skaitīti no Dark Portal (gads 0).
World of Warcraft notiek 25. gadā pēc portāla. Īpašvārdi abās valodās paliek angliski, kā spēlē.
"""
from deck import *  # noqa: F401,F403
import deck

init("laiks")

TXT, BG, GOLDC, MUTC, LINEC = "#EFE6D2", "#14110D", "#D4A24C", "#A3967C", "#3A3226"
RACE = {
    "troll": "#4FA3A0", "nelf": "#8E7CD8", "human": "#C9B8A0", "tauren": "#A8774A", "helf": "#E0C065",
    "gnome": "#D58AC0", "dwarf": "#B07A4F", "orc": "#C2483B", "forsaken": "#8C8C8C", "sky": "#6FB7E8",
}
CR = "© Blizzard Entertainment"


def num(n):
    s = f"{abs(n):,}"
    return s.replace(",", "\u202f") if deck.LANG == "lv" else s


def yr(n):
    if n < 0:
        return f"{num(n)} BDP"
    if n == 0:
        return T("Gads 0", "Year 0")
    return f"{n} ADP"


# ---------------------------------------------------------------- grafiki (SVG)

def svg_scale():
    rows = [(T("Troļļi", "Trolls"), -20055, "troll", T("~20 000 gadu", "~20,000 years")),
            ("Night Elves", -15000, "nelf", T("~15 000", "~15,000")),
            (T("Cilvēki (vrykul pēcteči)", "Humans (from vrykul)"), -15000, "human", T("~15 000", "~15,000")),
            (T("Tauren (no yaungol)", "Tauren (from yaungol)"), -12000, "tauren", T("~12 000", "~12,000")),
            ("High Elves (Quel'Thalas)", -6800, "helf", T("6 800", "6,800")),
            (T("Gnomi", "Gnomes"), -3000, "gnome", T("3 000", "3,000")),
            (T("Dwarfi", "Dwarves"), -2500, "dwarf", T("2 500", "2,500")),
            (T("Orki", "Orcs"), 0, "orc", T("25 gadi", "25 years")),
            ("Forsaken", 22, "forsaken", T("3 gadi", "3 years"))]
    x0, x1 = 330, 1250
    x = lambda y: x0 + (y + 20100) / (25 + 20100) * (x1 - x0)
    out = [f'<svg viewBox="0 0 1300 560" role="img" aria-label="{T("Cik ilgi katra rase dzīvo Azerotā", "How long each race has lived on Azeroth")}">']
    for y, lab in [(-20000, T("20 000 g. pirms portāla", "20,000 years before the Portal")), (-10000, T("10 000", "10,000")),
                   (0, "Dark Portal")]:
        out.append(f'<line x1="{x(y):.0f}" y1="10" x2="{x(y):.0f}" y2="500" stroke="{LINEC}" stroke-width="1.5"/>')
        anchor = "end" if y == 0 else "start" if y == -20000 else "middle"
        out.append(f'<text x="{x(y):.0f}" y="535" text-anchor="{anchor}" class="t-axis">{lab}</text>')
    for i, (lab, start, key, txt) in enumerate(rows):
        y = 18 + i * 54
        w = max(3, x(25) - x(start))
        col = RACE[key]
        out.append(f'<text x="{x0-20}" y="{y+29}" text-anchor="end" class="t-lab" style="font-size:25px">{e(lab)}</text>')
        out.append(f'<rect x="{x(25)-w:.1f}" y="{y+6}" width="{w:.1f}" height="34" fill="{col}"/>')
        if w > 200:
            out.append(f'<text x="{x(start)+14:.0f}" y="{y+31}" class="t-small" fill="{BG}" style="font-weight:600">{e(txt)}</text>')
        else:
            out.append(f'<text x="{x(25)-w-12:.0f}" y="{y+31}" text-anchor="end" class="t-small" fill="{col}" style="font-weight:600">{e(txt)}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_recent():
    ev = [(0, T("Dark Portal: orki ierodas", "Dark Portal: the orcs arrive"), True, 1, "start"),
          (6, T("Portālu iznīcina", "The Portal is destroyed"), False, 1, "middle"),
          (8, T("Orki internment camps", "Orcs in internment camps"), True, 1, "middle"),
          (17, T("Thrall izlaužas", "Thrall breaks out"), False, 1, "middle"),
          (20, "Third War; Blood Elves", True, 1, "end"),
          (22, "Forsaken", False, 1, "end"),
          (23, "Orgrimmar", True, 2, "start"),
          (25, T("World of Warcraft: mēs esam šeit", "World of Warcraft: we are here"), False, 2, "end")]
    x = lambda y: 70 + y / 25 * 1150
    base = 270
    out = [f'<svg viewBox="0 0 1300 540" role="img" aria-label="{T("Pēdējie 25 gadi Azerotā", "The last 25 years on Azeroth")}">',
           f'<line x1="40" y1="{base}" x2="1260" y2="{base}" stroke="{TXT}" stroke-width="3"/>']
    for y in range(0, 26, 5):
        out.append(f'<text x="{x(y):.0f}" y="{base+44}" text-anchor="middle" class="t-axis">{y} ADP</text>')
    for i, (y, t, up, lvl, anchor) in enumerate(ev):
        last = y == 25
        col = GOLDC if last else RACE["orc"] if i < 4 else TXT
        lines = wrap(t, 20)
        if up:
            ytxt = base - 60 - (lvl - 1) * 110
            ys = [ytxt - (len(lines) - 1 - j) * 30 for j in range(len(lines))]
            y_end = ytxt + 12
        else:
            ytxt = base + 100 + (lvl - 1) * 90
            ys = [ytxt + j * 30 for j in range(len(lines))]
            y_end = ytxt - 26
        out.append(f'<line x1="{x(y):.0f}" y1="{base}" x2="{x(y):.0f}" y2="{y_end}" stroke="{LINEC}" stroke-width="2"/>')
        out.append(f'<circle cx="{x(y):.0f}" cy="{base}" r="{15 if last else 10}" fill="{col}"/>')
        dx = {"start": -6, "end": 6, "middle": 0}[anchor]
        for yy, l in zip(ys, lines):
            out.append(f'<text x="{x(y)+dx:.0f}" y="{yy}" text-anchor="{anchor}" class="t-small" fill="{col}">{e(l)}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_tree():
    nodes = {
        "troll": (650, 40, T("Troļļi", "Trolls"), T("~20 000 BDP", "~20,000 BDP"), "troll"),
        "zand": (150, 190, "Zandalari", "Zuldazar", "troll"),
        "guru": (420, 190, "Gurubashi, Amani", T("džungļi, meži", "jungles, forests"), "troll"),
        "dark": (880, 190, "Dark Trolls", "Kalimdor", "troll"),
        "nelf": (880, 330, "Night Elves", T("~15 000 BDP", "~15,000 BDP"), "nelf"),
        "high": (880, 470, "High Elves", T("7 300 BDP trimda", "7,300 BDP exile"), "helf"),
        "blood": (880, 610, "Blood Elves", "20 ADP", "orc"),
        "sky": (1160, 470, "Skyborne", T("~7 000 g. Skywall", "~7,000 yrs in Skywall"), "sky"),
    }
    edges = [("troll", "zand"), ("troll", "guru"), ("troll", "dark"), ("dark", "nelf"), ("nelf", "high"), ("nelf", "sky"),
             ("high", "blood")]
    out = [f'<svg viewBox="0 0 1300 680" role="img" aria-label="{T("Troļļu ciltskoks", "The troll family tree")}">']
    for a, b in edges:
        xa, ya = nodes[a][:2]
        xb, yb = nodes[b][:2]
        out.append(f'<path d="M{xa},{ya+34} C{xa},{(ya+yb)/2+10} {xb},{(ya+yb)/2-10} {xb},{yb-34}" fill="none" stroke="{MUTC}" stroke-width="2"/>')
    for k, (cx, cy, name, sub, col) in nodes.items():
        c = RACE[col]
        out.append(f'<rect x="{cx-135}" y="{cy-34}" width="270" height="68" rx="6" fill="{BG}" stroke="{c}" stroke-width="3"/>')
        out.append(f'<text x="{cx}" y="{cy-2}" text-anchor="middle" class="t-lab" style="font-size:26px" fill="{c}">{e(name)}</text>')
        out.append(f'<text x="{cx}" y="{cy+24}" text-anchor="middle" class="t-axis" style="font-size:19px">{e(sub)}</text>')
    out.append(f'<text x="420" y="330" text-anchor="middle" class="t-small" fill="{MUTC}">{T("Troļļi un elfi: ienaidnieki", "Trolls and elves: enemies")}</text>')
    out.append(f'<text x="420" y="362" text-anchor="middle" class="t-small" fill="{MUTC}">{T("jau 6 800 gadus.", "for 6,800 years.")}</text>')
    out.append(f'<text x="420" y="394" text-anchor="middle" class="t-small" fill="{GOLDC}">{T("Radi. Neviens nav pateicis.", "Related. Nobody told them.")}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_origins():
    cols = [
        (T("Titānu radījumi", "Titan creations"), [
            [("Vrykul", "human", False), (T("Cilvēki", "Humans"), "human", True), ("Undead", "forsaken", True)],
            [("Earthen", "dwarf", False), (T("Dwarfi", "Dwarves"), "dwarf", True)],
            [("Mechagnomes", "gnome", False), (T("Gnomi", "Gnomes"), "gnome", True)]]),
        (T("Troļļi", "Trolls"), [
            [(T("Troļļi", "Trolls"), "troll", True)],
            [("Dark Trolls", "troll", False), ("Night Elves", "nelf", True), ("Skyborne", "sky", True)]]),
        ("Kalimdor", [[("Yaungol", "tauren", False), ("Tauren", "tauren", True)]]),
        ("Draenor", [[(T("Orki", "Orcs"), "orc", True)]]),
    ]
    widths = [430, 330, 260, 240]
    out = [f'<svg viewBox="0 0 1300 600" role="img" aria-label="{T("WoW Forever rasu izcelsme", "Where the WoW Forever races come from")}">']
    x = 20
    for (head, chains), w in zip(cols, widths):
        out.append(f'<text x="{x}" y="34" class="t-head" style="font-size:32px" fill="{GOLDC}">{e(head)}</text>')
        out.append(f'<line x1="{x}" y1="50" x2="{x+w-30}" y2="50" stroke="{LINEC}" stroke-width="2"/>')
        y = 80
        for chain in chains:
            for j, (name, key, playable) in enumerate(chain):
                c = RACE[key]
                out.append(f'<rect x="{x}" y="{y}" width="{w-40}" height="44" rx="5" fill="{c if playable else BG}" stroke="{c}" stroke-width="2"/>')
                out.append(f'<text x="{x+16}" y="{y+30}" class="t-small" fill="{BG if playable else c}" style="font-weight:600">{e(name)}</text>')
                if j < len(chain) - 1:
                    out.append(f'<text x="{x+(w-40)/2:.0f}" y="{y+68}" text-anchor="middle" class="t-small" fill="{MUTC}">↓</text>')
                    y += 74
                else:
                    y += 62
            y += 14
        x += w
    out.append(f'<rect x="20" y="562" width="26" height="22" rx="4" fill="{GOLDC}"/>')
    out.append(f'<text x="58" y="580" class="t-axis">{T("pilnā krāsā: spēlējama WoW Forever rase", "solid: playable in WoW Forever")}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_history():
    st = [(T("Senatnē", "Ancient times"), "Old Gods", T("ierodas un uzceļ Black Empire", "arrive and build the Black Empire"), "forsaken"),
          (T("Senatnē", "Ancient times"), T("Titāni", "Titans"), T("ieslēdz Old Gods pazemē", "lock the Old Gods underground"), "sky"),
          (T("Senatnē", "Ancient times"), "Keepers", T("sakārto pasauli, iesēj dzīvību", "shape the world, seed life"), "sky"),
          (T("~20 000 BDP", "~20,000 BDP"), T("Troļļi", "Trolls"), T("pirmās impērijas", "the first empires"), "troll"),
          (T("~15 000 BDP", "~15,000 BDP"), "Night Elves", T("pie Well of Eternity", "at the Well of Eternity"), "nelf"),
          (T("10 000 BDP", "10,000 BDP"), "Sundering", T("kontinents saplīst", "the continent breaks apart"), "helf"),
          (T("Gads 0", "Year 0"), "Dark Portal", T("ierodas orki", "the orcs arrive"), "orc"),
          ("25 ADP", "World of Warcraft", T("mēs esam šeit", "we are here"), "sky")]
    n = len(st)
    x = lambda i: 90 + i * (1120 / (n - 1))
    base = 250
    out = [f'<svg viewBox="0 0 1300 470" role="img" aria-label="{T("Azerotas vēsture vienā līnijā", "The history of Azeroth on one line")}">',
           f'<line x1="40" y1="{base}" x2="1260" y2="{base}" stroke="{TXT}" stroke-width="3"/>']
    for i, (when, what, sub, key) in enumerate(st):
        c = RACE[key] if key != "forsaken" else "#9B7FD1"
        up = i % 2 == 0
        out.append(f'<circle cx="{x(i):.0f}" cy="{base}" r="13" fill="{c}"/>')
        y0 = base - 40 if up else base + 58
        if up:
            out.append(f'<text x="{x(i):.0f}" y="{y0-64}" text-anchor="middle" class="t-axis">{e(when)}</text>')
            out.append(f'<text x="{x(i):.0f}" y="{y0-32}" text-anchor="middle" class="t-lab" style="font-size:26px" fill="{c}">{e(what)}</text>')
            for j, l in enumerate(wrap(sub, 18)[:2]):
                out.append(f'<text x="{x(i):.0f}" y="{y0 + j*26 - 4}" text-anchor="middle" class="t-small" style="font-size:20px">{e(l)}</text>')
        else:
            out.append(f'<text x="{x(i):.0f}" y="{y0}" text-anchor="middle" class="t-axis">{e(when)}</text>')
            out.append(f'<text x="{x(i):.0f}" y="{y0+32}" text-anchor="middle" class="t-lab" style="font-size:26px" fill="{c}">{e(what)}</text>')
            for j, l in enumerate(wrap(sub, 18)[:2]):
                out.append(f'<text x="{x(i):.0f}" y="{y0 + 62 + j*26}" text-anchor="middle" class="t-small" style="font-size:20px">{e(l)}</text>')
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- karte (taustiņš M)

def map_data():
    # x, y procentos uz WorldMap-World_c60.jpg (1002 × 668)
    P = {
        "kalimdor": (22.9, 44.9, "Kalimdor"), "zuldazar": (52.9, 68.9, "Zandalar, Zuldazar"),
        "zulaman": (87.6, 21.5, "Zul'Aman"),
        "well": (49.9, 49.4, T("Well of Eternity (tagad Maelstrom)", "Well of Eternity (now the Maelstrom)")),
        "northrend": (69.9, 4.0, T("Northrend (ziemeļos, ārpus kartes)", "Northrend (to the north, off the map)")),
        "feralas": (16.8, 62.5, "Feralas, Eldre'Thalas"), "mulgore": (22.2, 53.6, "Mulgore"), "hyjal": (29.9, 28.4, "Mount Hyjal"),
        "quel": (86.3, 12.7, "Quel'Thalas"), "gnomeregan": (74.6, 50.2, "Dun Morogh, Gnomeregan"), "uldaman": (81.3, 57.4, "Uldaman"),
        "ironforge": (76.4, 51.6, "Ironforge"), "arathi": (77.3, 37.4, "Arathi"), "stv": (73.4, 74.1, "Stranglethorn"),
        "draenor": (90.5, 90.0, T("Draenor (cita pasaule)", "Draenor (another world)")), "portal": (81.0, 70.4, "Dark Portal"),
        "lordaeron": (73.6, 35.0, "Lordaeron"), "undercity": (70.4, 27.7, "Lordaeron, Undercity"),
        "durotar": (31.0, 49.4, "Durotar, Orgrimmar"),
        "skywall": (47.9, 6.0, T("Skywall (debesīs, ārpus kartes)", "Skywall (in the sky, off the map)")),
        "echo": (30.4, 56.2, "Echo Isles"),
    }
    ev = [
        (T("Senatnē", "Ancient times"), "?", "well", T("Old Gods un titāni", "Old Gods and titans"),
         T("Old Gods ierodas un paverdzina planētas stihijas. Titāni ar savu armiju viņus sakauj un ieslēdz pazemē.",
           "The Old Gods arrive and enslave the planet’s elements. The titans and their army defeat them and lock them underground.")),
        (T("Senatnē", "Ancient times"), "", "well", T("Pasaules sakārtošana", "The Ordering"),
         T("Keepers veido kontinentu Kalimdor un iesēj dzīvību. Vidū izveidojas Well of Eternity.",
           "The Keepers shape the continent of Kalimdor and seed life. The Well of Eternity forms at its centre.")),
        (-20055, "−20k", "kalimdor", T("Troļļi ir pirmie", "The trolls are first"),
         T("Troļļi veido pirmās apmetnes Kalimdor ziemeļos un lielākas pilsētas dienvidos. Vēl nav ne elfu, ne cilvēku.",
           "Trolls build the first settlements in northern Kalimdor and larger cities in the south. No elves, no humans yet.")),
        (-16000, "−16k", "zuldazar", "Empire of Zul",
         T("Zandalari uz Zuldazar nogāzēm. Troļļi sakauj aqir kukaiņu impēriju; bēgļi izveido Ahn'Qiraj un Azjol-Nerub.",
           "The Zandalari on the slopes of Zuldazar. The trolls defeat the aqir insect empire; the survivors found Ahn'Qiraj and Azjol-Nerub.")),
        (-16000, "", "zulaman", "Zul'Aman",
         T("Amani troļļi dibina Zul'Aman vietā, kur nogalināja C'Thrax Kith'ix.", "The Amani found Zul'Aman where they slew the C'Thrax Kith'ix.")),
        (-15000, "−15k", "well", T("Dark Trolls kļūst par Night Elves", "Dark trolls become Night Elves"),
         T("Viena Dark Trolls cilts apmetas pie Well of Eternity. Paaudžu laikā arkānā enerģija viņus pārveido par kaldorei.",
           "A tribe of dark trolls settles by the Well of Eternity. Over generations its arcane energy turns them into the kaldorei.")),
        (-15000, "", "northrend", T("Vrykul → cilvēki", "Vrykul → humans"),
         T("Curse of Flesh skar Dragonflayer vrykul. Bērni piedzimst mazi un vāji: cilvēku senči.",
           "The Curse of Flesh strikes the Dragonflayer vrykul. Their children are born small and weak: the ancestors of humans.")),
        (-12000, "−12k", "mulgore", "Yaungol → Tauren",
         T("Yaungol klejo pa centrālo Kalimdor Cenarius vadībā. No viņiem vēlāk izveidojas tauren.",
           "The yaungol roam central Kalimdor under Cenarius. The tauren later descend from them.")),
        (-10000, "−10k", "well", "War of the Ancients, Sundering",
         T("Azshara ielaiž Burning Legion. Malfurion iznīcina Well of Eternity, un 80% Kalimdor nogrimst.",
           "Azshara lets in the Burning Legion. Malfurion destroys the Well of Eternity, and 80% of Kalimdor sinks.")),
        (-10000, "", "hyjal", "Nordrassil",
         T("Uz Mount Hyjal iestāda World Tree. Night Elves kļūst nemirstīgi (līdz Third War).",
           "The World Tree is planted on Mount Hyjal. The Night Elves become immortal (until the Third War).")),
        (-7300, "−7.3k", "quel", T("Highborne trimda", "The Highborne exile"),
         T("Highborne izraida par maģiju. Viņi kuģo uz austrumiem, un āda zaudē violeto toni.",
           "The Highborne are exiled for using magic. They sail east, and their skin loses its violet hue.")),
        (-7000, "−7k", "feralas", T("Skyborne aizlido", "The Skyborne fly away"),
         T("Shal'nan nemiernieki bēg no Eldre'Thalas. Vēja gari paceļ viņu salu Zephras uz Skywall. Tur viņi nodzīvo ~7 000 gadu.",
           "The Shal'nan's rebels flee Eldre'Thalas. The wind spirits lift their island, Zephras, into Skywall. They stay there ~7,000 years.")),
        (-6800, "−6.8k", "quel", "Quel'Thalas",
         T("Highborne dibina Quel'Thalas un sāk saukties par High Elves. Tieši Amani troļļu mežos.",
           "The Highborne found Quel'Thalas and start calling themselves High Elves. Right in the Amani trolls' forests.")),
        (-3000, "−3k", "gnomeregan", T("Mechagnomes → gnomi", "Mechagnomes → gnomes"),
         T("Curse of Flesh pārvērš Uldaman mechagnomes par gnomiem. Viņi aiziet uz Dun Morogh un aizmirst, kas bija.",
           "The Curse of Flesh turns the mechagnomes of Uldaman into gnomes. They move to Dun Morogh and forget what they were.")),
        (-2800, "−2.8k", "arathi", "Troll Wars",
         T("Arathor cilvēki un elfi kopā sakauj Amani. Par to elfi māca cilvēkiem maģiju.",
           "The humans of Arathor and the elves defeat the Amani together. In return the elves teach humans magic.")),
        (-2500, "−2.5k", "ironforge", T("Dwarfi pamostas", "The dwarves awaken"),
         T("Earthen, kurus pārveidojis Curse of Flesh, pamostas Uldaman un dibina Ironforge.",
           "Earthen changed by the Curse of Flesh awaken in Uldaman and found Ironforge.")),
        (-1500, "−1.5k", "stv", T("Gurubashi pilsoņu karš", "The Gurubashi civil war"),
         T("Atal'ai fanātiķus izraida no Stranglethorn. Gurubashi impērija sabrūk; no tās nāk arī Darkspear.",
           "The Atal'ai fanatics are driven from Stranglethorn. The Gurubashi empire breaks apart; the Darkspear come from it too.")),
        (-800, "−800", "draenor", T("Orki parādās Draenor", "The orcs appear on Draenor"),
         T("Orki iznāk no Gorgrond alām un izplatās pa Draenor. Troļļiem tobrīd jau ir 19 000 gadu vēsture.",
           "The orcs emerge from the caverns of Gorgrond and spread across Draenor. By then the trolls have 19,000 years of history.")),
        (0, "0", "portal", "Dark Portal",
         T("Horde ienāk Azeroth. No šī brīža skaita visus gadus.", "The Horde enters Azeroth. Every year is counted from this moment.")),
        (8, "8", "lordaeron", "Internment camps",
         T("Pēc Second War lielākā daļa orku nonāk nometnēs. Thrall izlaužas starp 15. un 18. gadu.",
           "After the Second War most orcs end up in camps. Thrall breaks out between years 15 and 18.")),
        (20, "20", "undercity", "Third War",
         T("Plague iznīcina Lordaeron. Kael'thas pārdēvē High Elves par Blood Elves. Horde kuģo uz Kalimdor.",
           "The Plague destroys Lordaeron. Kael'thas renames the High Elves Blood Elves. The Horde sails to Kalimdor.")),
        (21, "21", "echo", "Darkspear",
         T("Darkspear troļļi ir ar Thrall un Horde. Vienīgie vietējie Hordē.",
           "The Darkspear trolls are with Thrall and the Horde. The only locals in the Horde.")),
        (22, "22", "undercity", "Forsaken",
         T("Sylvanas atbrīvo daļu Undead no Lich King. Rodas Forsaken.", "Sylvanas frees some of the undead from the Lich King. The Forsaken are born.")),
        (23, "23", "durotar", "Orgrimmar",
         T("Orki apmetas Durotar un dibina Orgrimmar. Forsaken pievienojas Horde.", "The orcs settle Durotar and found Orgrimmar. The Forsaken join the Horde.")),
        (25, "25", "skywall", T("WoW Forever: mēs esam šeit", "WoW Forever: we are here"),
         T("Skyborne atgriežas no Skywall: High Order pie Alliance (Dalaran), Windshapers pie Horde (Mulgore). Un mēs logojamies iekšā.",
           "The Skyborne return from Skywall: the High Order to the Alliance (Dalaran), the Windshapers to the Horde (Mulgore). And we log in.")),
    ]
    places = {k: {"x": v[0], "y": v[1], "name": v[2]} for k, v in P.items()}
    return {
        "kind": "image", "image": "img/worldmap.jpg", "aspect": round(1002 / 668, 4),
        "title": T("Azerotas karte", "Map of Azeroth"), "places": places,
        "events": [{"label": y if isinstance(y, str) else yr(y), "tick": tick, "place": p, "title": t, "text": x}
                   for y, tick, p, t, x in ev],
    }


# ---------------------------------------------------------------- slaidi

def slides():
    S("title", main="zandalari_troll", other="kalimdor_landmass", title=T("Kur pazuda laiks?", "Where Did the Time Go?"),
      main_alt="Zandalari troll", other_alt=T("Kalimdor pirms Sundering", "Kalimdor before the Sundering"),
      text=T("Azerotas rasu sociālantropomorfoloģisks pētījums", "A socio-anthropomorphological study of the races of Azeroth"),
      by="Igors Uhaņs · World of Warcraft Forever LV",
      credit=f"Zandalari troll; Kalimdor ({CR})",
      notes=T("Akadēmisks tonis, nopietna seja. Šis ir zinātnisks referāts. Visi gadi skaitīti no Dark Portal atvēršanas (gads 0): BDP ir pirms, ADP pēc. Mūsu serveris dzīvo 25. gadā pēc portāla. Taustiņš M atver karti ar laika līniju.",
              "Academic tone, straight face. This is a scientific paper. All years are counted from the opening of the Dark Portal (year 0): BDP is before, ADP after. Our realm lives in year 25 after the Portal. Press M for the map with the timeline."))

    # ------------------------------------------------ ievads tiem, kas nav spēlējuši
    S("word", text=T("Vispirms: kas ir Azerota?", "First: what is Azeroth?"),
      sub=T("Īss ievads tiem, kas Warcraft nav spēlējuši", "A short intro for those who have never played Warcraft"), dark=True,
      notes=T("Šī daļa ir tiem, kas Warcraft nekad nav redzējuši. Pēc tam viss pārējais būs saprotams.",
              "This part is for people who have never seen Warcraft. After it, everything else will make sense."))

    S("full", img="worldmap", fit="contain", title=T("Azerota ir planēta", "Azeroth is a planet"),
      text=T("Fantāzijas pasaule no Blizzard spēlēm Warcraft (kopš 1994) un World of Warcraft (kopš 2004). Divi lieli kontinenti un okeāns ar milzu virpuli vidū.",
             "The fantasy world of Blizzard’s Warcraft games (since 1994) and World of Warcraft (since 2004). Two big continents and an ocean with a giant whirlpool in the middle."),
      credit=T("Azerotas pasaules karte", "World map of Azeroth") + f" ({CR})",
      notes=T("Pa kreisi Kalimdor, pa labi Eastern Kingdoms, vidū Maelstrom. Šovakar runājam par World of Warcraft: Forever (2026). Visa Warcraft vēsture skaita gadus no Dark Portal atvēršanas; spēle notiek 25. gadā pēc tā. Taustiņš M atver šo karti ar laika līniju jebkurā brīdī.",
              "Kalimdor on the left, the Eastern Kingdoms on the right, the Maelstrom in the middle. Tonight is about World of Warcraft: Forever (2026). Warcraft history counts years from the opening of the Dark Portal; the game is set in year 25 after it. Press M at any time for this map with a timeline."))

    S("full", img="black_empire", title=T("Sākumā bija Old Gods", "In the beginning were the Old Gods"),
      text=T("Tumsas būtnes no Void ietriecas jaunajā planētā, paverdzina tās stihijas un uzceļ Black Empire.",
             "Creatures of the Void crash into the young planet, enslave its elements and build the Black Empire."),
      credit=f"Black Empire ({CR})",
      notes=T("Warcraft kosmoloģijā Void lords radīja Old Gods un sūtīja tos samaitāt jaunas pasaules dvēseles. Azerotā viņi paverdzina Elemental Lords: uguns, ūdens, zemes un gaisa valdniekus.",
              "In Warcraft cosmology the Void lords created the Old Gods and sent them to corrupt young world-souls. On Azeroth they enslave the Elemental Lords, the rulers of fire, water, earth and air."))

    S("full", img="pantheon_of_order", title=T("Tad ierodas titāni", "Then the titans arrive"),
      text=T("Kosmiski celtnieki. Planētas iekšienē viņi atrod guļošu pasaules dvēseli: topošu titānu.",
             "Cosmic builders. Inside the planet they find a sleeping world-soul: a titan waiting to be born."),
      credit=f"Pantheon of Order ({CR})",
      notes=T("Pati Azerota ir dzīva: tās kodolā guļ topošs titāns. Tāpēc visi par viņu karo, gan Old Gods, gan dēmoni.",
              "Azeroth itself is alive: a titan-to-be sleeps in its core. That is why everyone fights over it, the Old Gods and the demons alike."))

    S("portrait", img="titan_forged", title=T("Titānu armija", "The titans’ army"),
      text=T("Akmens un metāla kalpi, titan-forged, sakauj Old Gods un ieslēdz tos pazemē. Tur viņi arī paliek. Pagaidām.",
             "Servants of stone and metal, the titan-forged, defeat the Old Gods and lock them underground. That is where they stay. For now."),
      credit=f"Titan-forged vs. Elemental Lords ({CR})",
      notes=T("Titāni radīja titan-forged tieši karam ar Old Gods. Vienu no tiem, Y'Shaarj, viņi izrāva no zemes, un brūcē vēlāk izveidojās Well of Eternity.",
              "The titans created the titan-forged precisely to fight the Old Gods. One of them, Y'Shaarj, they tore out of the ground, and the Well of Eternity later formed in the wound."))

    S("portrait", img="keeper", title=T("Keepers sakārto pasauli", "The Keepers order the world"),
      text=T("Viņi veido kalnus un upes un iesēj dzīvību. Tad titāni aiziet, un Keepers paliek pieskatīt.",
             "They shape mountains and rivers and seed life. Then the titans leave, and the Keepers stay behind to watch over it."),
      credit=f"Keepers, World of Warcraft: Chronicle ({CR})",
      notes=T("To sauc par Ordering of Azeroth. Keepers mājvieta ir Ulduar Northrend. Vēlāk Old Gods vienu no viņiem, Loken, samaitā.",
              "This is called the Ordering of Azeroth. The Keepers’ home is Ulduar in Northrend. Later the Old Gods corrupt one of them, Loken."))

    S("full", img="kalimdor_landmass", fit="contain", title=T("Viens kontinents", "One continent"),
      text=T("Pēc sakārtošanas viss ir vienā gabalā: Kalimdor. Vidū Well of Eternity. Atcerieties to aku, tā vēl uzsprāgs.",
             "After the Ordering it is all one piece: Kalimdor. The Well of Eternity in the middle. Remember that well: it will explode."),
      credit=T("Kalimdor pirms Sundering, „World of Warcraft: Chronicle”", "Kalimdor before the Sundering, “World of Warcraft: Chronicle”") + f" ({CR})",
      notes=T("Salīdzini ar pirmo karti: pēc 10 000 gadiem šī zeme saplīsīs vairākos kontinentos.",
              "Compare it with the first map: 10,000 years before the Portal this land will break into several continents."))

    S("portrait", img="curse_of_flesh", title=T("Old Gods atbild: Curse of Flesh", "The Old Gods strike back: the Curse of Flesh"),
      text=T("Titānu akmens kalpi pamazām kļūst par miesu un asinīm. No viņiem vēlāk cēlušies cilvēki, dwarfi un gnomi.",
             "The titans’ stone servants slowly turn into flesh and blood. Humans, dwarves and gnomes will later descend from them."),
      credit=f"Curse of Flesh ({CR})",
      notes=T("Turiet prātā epilogam: daudzas „parastās” rases ir sabojāti titānu roboti.",
              "Keep this in mind for the epilogue: many of the “ordinary” races are broken titan robots."))

    S("chart", title=T("Azerotas vēsture vienā līnijā", "The history of Azeroth on one line"), svg=svg_history(),
      note=T("BDP: gadi pirms Dark Portal, ADP: pēc. Līnija nav mērogā; mērogā būs pēc brīža.",
             "BDP: years before the Dark Portal, ADP: after. The line is not to scale; the scaled version comes shortly."),
      notes=T("Šis ir viss stāsts īsumā. Tālāk iesim pa to soli pa solim.", "This is the whole story in brief. Next we walk along it step by step."))

    S("pair", a=("alliance", "Alliance"), b=("horde", "Horde"), fit="contain",
      title=T("Divas puses: Alliance un Horde", "Two sides: the Alliance and the Horde"),
      text=T("Spēlē katrs izvēlas pusi. Alliance: cilvēki, dwarfi, gnomi, Night Elves. Horde: orki, troļļi, Tauren, Undead.",
             "In the game everyone picks a side. Alliance: humans, dwarves, gnomes, Night Elves. Horde: orcs, trolls, Tauren, Undead."),
      credit=T("Frakciju ģerboņi", "Faction crests") + f" ({CR})",
      notes=T("WoW Forever jaunā rase Skyborne ir abās pusēs. Tālāk jautājums: kurš no viņiem Azerotā ir dzīvojis visilgāk?",
              "WoW Forever’s new race, the Skyborne, is on both sides. Next question: which of them has lived on Azeroth the longest?"))

    S("word", text=T("Kurš Azerotā dzīvo visilgāk?", "Who has lived on Azeroth the longest?"),
      sub=T("Pareizā atbilde dažus no jums nepriecēs.", "Some of you will not like the answer."),
      notes=T("Pajautā zālei. Ļauj minēt: elfi? cilvēki? dwarfi? Visi kļūdās.", "Ask the room. Let them guess: elves? humans? dwarves? Everyone is wrong."))

    S("number", n=T("~20 000", "~20,000"),
      text=T("gadu pirms Dark Portal troļļi jau būvē apmetnes Kalimdor.\nPirmie. Pirms visiem.",
             "years before the Dark Portal, trolls are already building settlements in Kalimdor.\nFirst. Before everyone."),
      img="troll", credit=f"Troll ({CR})",
      notes=T("Avots: Warcraft wiki laika līnija. Ap 20 055 BDP troļļi veido pirmās apmetnes Kalimdor ziemeļos, lielākas pilsētas dienvidos.",
              "Source: the Warcraft wiki timeline. Around 20,055 BDP trolls build their first settlements in northern Kalimdor, larger cities in the south."))

    S("full", img="zuldazar", title=T("16 000 BDP: Empire of Zul", "16,000 BDP: the Empire of Zul"),
      text=T("Zandalari uz Zuldazar nogāzēm. Pirmā lielā civilizācija. Kaimiņos tikai milzu kukaiņi.",
             "The Zandalari on the slopes of Zuldazar. The first great civilisation. The only neighbours are giant insects."),
      credit=f"Zuldazar ({CR})",
      notes=T("Troļļi karo ar aqir impēriju Azj'Aqir un uzvar. Izdzīvojušie aqir aizbēg un izveido Ahn'Qiraj un Azjol-Nerub. Jā, to pašu Ahn'Qiraj, ko jūs reidojat. Troļļi tos izdzina pirmie.",
              "The trolls fight the aqir empire of Azj'Aqir and win. The surviving aqir flee and found Ahn'Qiraj and Azjol-Nerub. Yes, the same Ahn'Qiraj you raid. The trolls kicked them out first."))

    S("gallery", items=[("zandalari_empire", "Zandalari", T("priesteri, Zuldazar", "priests, Zuldazar")),
                        ("gurubashi_empire", "Gurubashi", T("džungļi, Stranglethorn", "jungle, Stranglethorn")),
                        ("amani_empire", "Amani", T("meži, Zul'Aman", "forests, Zul'Aman"))],
      title=T("Trīs impērijas, viena tauta", "Three empires, one people"), credit=T("Cilšu ģerboņi", "Tribal crests") + f" ({CR})", fit="contain",
      notes=T("Amani dibina Zul'Aman vietā, kur nogalināja C'Thrax Kith'ix. Troļļi pārvalda Azeroth vēl pirms elfiem.",
              "The Amani found Zul'Aman where they slew the C'Thrax Kith'ix. The trolls rule Azeroth before the elves even exist."))

    S("chart", title=T("Kas cik ilgi te dzīvo", "Who has been here how long"), svg=svg_scale(),
      note=T("Gadi līdz World of Warcraft (25 ADP). Orku svītriņa ir tik šaura, ka to nevar redzēt.",
             "Years up to World of Warcraft (25 ADP). The orc bar is so thin you cannot see it."),
      notes=T("Galvenais grafiks. Parādi ar pirkstu labo apakšējo stūri: orki. 25 gadi no ~20 000. Tie ir 0,12 procenti.",
              "The key chart. Point at the bottom right corner: the orcs. 25 years out of ~20,000. That is 0.12 percent."))

    S("word", text=T("Bet tad viena cilts aizgāja.", "But then one tribe left."), sub=T("Uz ziemeļiem. Pie ezera.", "North. To a lake."), dark=True)

    S("full", img="dark_troll", fit="contain", title=T("Dark Trolls pie Well of Eternity", "Dark trolls at the Well of Eternity"),
      text=T("~15 000 BDP viena Dark Trolls cilts apmetas krastā. Akas ūdens ir… specifisks.",
             "Around 15,000 BDP a tribe of dark trolls settles on its shore. The water is… special."),
      credit=T("Kalimdor, karte no „World of Warcraft: Chronicle”", "Kalimdor, map from “World of Warcraft: Chronicle”") + f" ({CR})",
      notes=T("Fakts: Dark Trolls cilts migrē uz Kalimdor centru un apmetas pie Well of Eternity. Paaudžu laikā akas arkānā enerģija viņus pārveido.",
              "Fact: a tribe of dark trolls migrates to the heart of Kalimdor and settles by the Well of Eternity. Over generations its arcane energy transforms them."))

    S("full", img="well_of_eternity", title=T("Paaudzēs maģija viņus pārveido", "Over generations, magic changes them"),
      text=T("Gudrāki, garāki, violeti. Sauc sevi par kaldorei. Par troļļiem vairs nerunā.",
             "Smarter, taller, purple. They call themselves kaldorei. They no longer talk about the trolls."),
      credit=f"Zin-Azshari, Well of Eternity ({CR})",
      notes=T("Kaldorei = Night Elves, „Zvaigžņu bērni”. Sociālantropomorfoloģiski: klasiska augšupēja mobilitāte. Pārceļas uz labāku rajonu un izliekas, ka laukos nekad nav dzīvojuši.",
              "Kaldorei = Night Elves, “children of the stars”. Socio-anthropomorphologically: classic upward mobility. Move to a better neighbourhood and pretend you never lived in the countryside."))

    S("pair", a=("jungle_troll", "Troll"), b=("night_elf", "Night Elves"),
      title=T("Atrodi piecas atšķirības", "Spot five differences"),
      text=T("Ausis: paliek. Ilkņi: pazūd. Augstprātība: parādās.", "Ears: stay. Tusks: gone. Arrogance: arrives."),
      credit=f"Jungle troll; Malfurion, Tyrande, Illidan ({CR})",
      notes=T("Ļauj zālei paskatīties. Garas ausis, violeta āda, nakts dzīvesveids. Pirms 15 000 gadiem tie bija viens ģimenes galds.",
              "Let the room look. Long ears, purple skin, a nocturnal life. 15,000 years ago they sat at the same family table."))

    S("list", title=T("Antropomorfoloģiskais salīdzinājums", "Anthropomorphological comparison"),
      rows=[(T("Ausis", "Ears"), T("garas → garas", "long → long")), (T("Āda", "Skin"), T("tumši violeta → violeta", "dark purple → purple")),
            (T("Ilkņi", "Tusks"), T("ir → nav", "yes → no")), (T("Aktīvi", "Active"), T("naktīs → naktīs (pat nosaukumā)", "at night → at night (it’s in the name)")),
            (T("Attieksme pret troļļiem", "Attitude to trolls"), T("→ „kas tie tādi?”", "→ “who?”"))],
      note=T("Pa kreisi Dark Trolls, pa labi Night Elves. Secinājums atstāts klausītāju ziņā.",
             "Left: dark trolls. Right: Night Elves. Conclusions are left to the audience."),
      notes=T("Nopietna seja. Tu esi zinātnieks. Pēdējā rinda ir vienīgais, kas mainījies.",
              "Straight face. You are a scientist. The last line is the only thing that changed."))

    S("full", img="great_sundering", title=T("10 000 BDP: Sundering", "10,000 BDP: the Sundering"),
      text=T("Elfu karaliene pārspīlē ar maģiju. Well of Eternity uzsprāgst, 80% Kalimdor nogrimst.",
             "The elf queen overdoes the magic. The Well of Eternity explodes and 80% of Kalimdor sinks."),
      credit=f"Great Sundering ({CR})",
      notes=T("War of the Ancients: Azshara un Highborne ielaiž Burning Legion. Malfurion iznīcina aku, kontinents saplīst. Troļļu impērijas tikmēr turpina dzīvot savu dzīvi.",
              "The War of the Ancients: Azshara and the Highborne let in the Burning Legion. Malfurion destroys the Well, the continent breaks apart. The troll empires carry on with their lives."))

    S("portrait", img="queen_azshara", title="Queen Azshara",
      text=T("Elfu karaliene, kas nogremdēja kontinentu. Ģimenes pasākumos par viņu nerunā.",
             "The elf queen who sank a continent. Nobody mentions her at family gatherings."),
      credit=f"Queen Azshara ({CR})",
      notes=T("Pēc Sundering Azshara un viņas sekotāji nogrimst un kļūst par naga. Vēl viena pārbūve.",
              "After the Sundering Azshara and her followers sink and become naga. Another rebuild."))

    S("portrait", img="highborne", title=T("7 300 BDP: Highborne izraida", "7,300 BDP: the Highborne are exiled"),
      text=T("Par maģiju. Viņi kuģo uz austrumiem un pa ceļam zaudē violeto krāsu.",
             "For using magic. They sail east and lose their purple along the way."),
      credit=f"Highborne sorcerer ({CR})",
      notes=T("Fakts no laika līnijas: Highborne izraida no Kalimdor par arkānās maģijas lietošanu, viņi kuģo uz Eastern Kingdoms, un āda sāk zaudēt violeto toni.",
              "Fact from the timeline: the Highborne are exiled from Kalimdor for using arcane magic, sail to the Eastern Kingdoms, and their skin starts to lose its violet hue."))

    S("full", img="quel_thalas", title=T("6 800 BDP: Quel'Thalas", "6,800 BDP: Quel'Thalas"),
      text=T("High Elves apmetas ziemeļos. Tieši Amani troļļu mežos. Ļoti neveikli.",
             "The High Elves settle in the north. Right in the Amani trolls’ forests. Very awkward."),
      credit=f"Quel'Thalas ({CR})",
      notes=T("Elfi dibina Quel'Thalas un sāk saukties par High Elves. Zeme gan jau ir aizņemta: tur dzīvo Amani meža troļļi. Sākas tūkstošiem gadu ilgs kaimiņu strīds.",
              "The elves found Quel'Thalas and start calling themselves High Elves. The land is already taken, though: the Amani forest trolls live there. A neighbours’ feud of thousands of years begins."))

    S("pair", a=("forest_troll", "Forest troll"), b=("high_elf", "High Elf"),
      title=T("Kaimiņi. Radinieki. Nesarunājas.", "Neighbours. Relatives. Not on speaking terms."),
      text=T("Troļļi ienīst elfus jau 6 800 gadus. Neviens viņiem nav pateicis, ka viņi ir radi.",
             "The trolls have hated the elves for 6,800 years. Nobody has told them they are related."),
      credit=f"Forest troll; Ranger-General Sylvanas ({CR})",
      notes=T("Sociālantropomorfoloģijas kodols: brālēni, kuri nezina, ka ir brālēni.", "The core of socio-anthropomorphology: cousins who do not know they are cousins."))

    S("full", img="zul_aman", title=T("2 800 BDP: Troll Wars", "2,800 BDP: the Troll Wars"),
      text=T("Elfi un cilvēki kopā pret Amani. Par palīdzību elfi māca cilvēkiem maģiju.",
             "Elves and humans together against the Amani. As thanks, the elves teach humans magic."),
      credit=f"Zul'Aman ({CR})",
      notes=T("Fakts: Arathor cilvēki palīdz Quel'Thalas elfiem sakaut Amani, un elfi par to māca cilvēkiem arkāno maģiju. No tā vēlāk izaug Dalaran un visas cilvēku nepatikšanas ar dēmoniem.",
              "Fact: the humans of Arathor help the elves of Quel'Thalas defeat the Amani, and in return the elves teach them arcane magic. From that grow Dalaran and all of humanity’s trouble with demons."))

    S("portrait", img="blood_elf", title=T("Pirms ~5 gadiem: Blood Elves", "~5 years ago: Blood Elves"),
      text=T("Kael'thas pārdēvē High Elves par Blood Elves. Rebrendings numur trīs.", "Kael'thas renames the High Elves Blood Elves. Rebrand number three."),
      credit=f"Blood elves ({CR})",
      notes=T("Third War laikā (20 ADP) Kael'thas atgriežas Silvermoon un pārdēvē tautu par godu kritušajiem. Ceļš: troļļi → Night Elves → High Elves → Blood Elves. Trīs vārdu maiņas, viena ģimene.",
              "During the Third War (20 ADP) Kael'thas returns to Silvermoon and renames his people in honour of the fallen. The path: trolls → Night Elves → High Elves → Blood Elves. Three name changes, one family."))

    S("chart", title=T("Troļļu ciltskoks (saīsināts)", "The troll family tree (abridged)"), svg=svg_tree(),
      note=T("Visi elfi Azerotā ir troļļu pēcteči. Arī Skyborne.", "Every elf on Azeroth descends from trolls. The Skyborne too."),
      notes=T("Apstājies uz šī slaida. Ļauj tam iesūkties.", "Stop on this slide. Let it sink in."))

    S("word", text=T("Un tagad orki.", "And now the orcs."), dark=True,
      notes=T("Pauze. Zālē ir orki. Skaties viņiem acīs.", "Pause. There are orcs in the room. Look them in the eye."))

    S("full", img="dark_portal", title=T("Gads 0: Dark Portal", "Year 0: the Dark Portal"), side="right",
      text=T("Orki ierodas no Draenor. Šeit sākas visa gadu skaitīšana.", "The orcs arrive from Draenor. This is where all counting of years begins."),
      credit=f"Dark Portal, Glenn Rane ({CR})",
      notes=T("Gadi Warcraft vēsturē tiek skaitīti tieši no portāla atvēršanas: BDP (pirms) un ADP (pēc). Pat kalendārs griežas ap iebraucējiem.",
              "Warcraft history counts years from the Portal’s opening: BDP (before) and ADP (after). Even the calendar revolves around the newcomers."))

    S("number", n="25", text=T("gadi. Tik ilgi orki ir Azerotā.\nTroļļi te ir ~20 000.", "years. That is how long the orcs have been on Azeroth.\nThe trolls: ~20,000."),
      img="thrall", credit=f"Thrall ({CR})",
      notes=T("25 no 20 000 ir 0,12 procenti. Arī Draenor orki parādās tikai ap 800 BDP, kad troļļiem jau ir 19 000 gadu vēsture.",
              "25 out of 20,000 is 0.12 percent. Even on Draenor the orcs only appear around 800 BDP, when the trolls already have 19,000 years of history."))

    S("full", img="orgrimmar", title=T("Orgrimmar: ~2 gadi", "Orgrimmar: ~2 years"),
      text=T("Dibināta 23 ADP. Jaunāka par jūsu telefonu.", "Founded in 23 ADP. Younger than your phone."),
      credit=f"Orgrimmar ({CR})",
      notes=T("Fakts: orki apmetas Durotar un nosauc galvaspilsētu Orgrim Doomhammer vārdā 23 ADP. World of Warcraft sākas 25 ADP.",
              "Fact: the orcs settle Durotar and name their capital after Orgrim Doomhammer in 23 ADP. World of Warcraft starts in 25 ADP."))

    S("portrait", img="forsaken", title=T("Forsaken: ~3 gadi", "Forsaken: ~3 years"),
      text=T("Sylvanas tos atbrīvo 22 ADP. Juridiski: mazuļi.", "Sylvanas frees them in 22 ADP. Legally: toddlers."),
      credit=f"Mistress of Mixtures ({CR})",
      notes=T("Pēc Third War Sylvanas atbrīvo daļu Undead no Lich King varas, un tā rodas Forsaken. 23 ADP viņi pievienojas Horde.",
              "After the Third War Sylvanas frees some of the undead from the Lich King, and the Forsaken are born. In 23 ADP they join the Horde."))

    S("chart", title=T("Pēdējie 25 gadi", "The last 25 years"), svg=svg_recent(),
      note=T("Viss, ko orki Azerotā piedzīvojuši, ietilpst vienā cilvēka mūžā.", "Everything the orcs have lived through on Azeroth fits into one human lifetime."),
      notes=T("Thrall izlaužas no internment camp starp 15. un 18. gadu pēc portāla.", "Thrall breaks out of his internment camp sometime between years 15 and 18."))

    S("list", title=T("Secinājumi", "Conclusions"),
      rows=[(T("Troļļi", "Trolls"), T("vietējie, ~20 000 gadu", "locals, ~20,000 years")),
            (T("Elfi", "Elves"), T("troļļi, kas pārcēlās", "trolls who moved")),
            (T("Cilvēki, Tauren, dwarfi, gnomi", "Humans, Tauren, dwarves, gnomes"), T("pārbūvēti (sk. epilogu)", "rebuilt (see the epilogue)")),
            (T("Orki", "Orcs"), T("iebraucēji, 25 gadi", "newcomers, 25 years")), ("Forsaken", T("~3 gadi", "~3 years"))],
      note=T("Hordē vienīgie pamatiedzīvotāji ir troļļi.", "In the Horde, the only natives are the trolls."),
      notes=T("Lasīt lēnām, kā zinātniskās konferences noslēgumā.", "Read slowly, like the end of an academic conference."))

    S("full", img="echo_isles", title=T("Darkspear, jūs esat mājās.", "Darkspear, you are home."),
      text=T("Visi pārējie tikai atbrauca.", "Everyone else just arrived."), credit=f"Echo Isles ({CR})", dark=True)

    S("word", text=T("Tātad, kur pazuda laiks?", "So, where did the time go?"),
      sub=T("Troļļi to pavadīja Azerotā. Pārējie vēl tikai iekārtojas.", "The trolls spent it on Azeroth. Everyone else is still unpacking."),
      notes=T("Paldies. Jautājumi? Orki var jautāt pēdējie. Pēc tam epilogs.", "Thank you. Questions? Orcs go last. Then the epilogue."))

    # ------------------------------------------------ epilogs
    S("word", text=T("Epilogs", "Epilogue"), sub=T("No kurienes nāk katra WoW Forever rase", "Where each WoW Forever race comes from"), dark=True,
      notes=T("Deviņas spēlējamās rases. Alliance: cilvēki, dwarfi, gnomi, Night Elves, High Order Skyborne. Horde: orki, troļļi, Tauren, Undead, Windshaper Skyborne. Skyborne ir abās pusēs.",
              "Nine playable races. Alliance: humans, dwarves, gnomes, Night Elves, High Order Skyborne. Horde: orcs, trolls, Tauren, Undead, Windshaper Skyborne. The Skyborne are on both sides."))

    S("pair", a=("vrykul", "Vrykul"), b=("human", T("Cilvēks", "Human")),
      title=T("Cilvēki: saraukušies vrykul", "Humans: shrunken vrykul"),
      text=T("~15 000 BDP Curse of Flesh. Bērni piedzimst mazi un vāji. 2 800 BDP: Arathor. Tagad: Stormwind.",
             "~15,000 BDP, the Curse of Flesh. Children are born small and weak. 2,800 BDP: Arathor. Now: Stormwind."),
      credit=f"Victorious Vrykul; Cariel Roame ({CR})",
      notes=T("Fakts: Curse of Flesh skar Dragonflayer vrykul Northrend, viņu pēcnācēji piedzimst sīki, un to pēctečus vēlāk sauc par cilvēkiem. Ciltis apvienojas Arathor karalistē 2 800 BDP; vēlāk no tās izaug Stormwind, Lordaeron un citas.",
              "Fact: the Curse of Flesh strikes the Dragonflayer vrykul of Northrend, their offspring are born stunted, and their descendants are later called humans. The tribes unite as Arathor in 2,800 BDP, which later splits into Stormwind, Lordaeron and the rest."))

    S("pair", a=("earthen", "Earthen"), b=("dwarf", T("Dwarfs", "Dwarf")),
      title=T("Dwarfi: akmens, kas kļuva par miesu", "Dwarves: stone that became flesh"),
      text=T("Titānu radīti earthen. 2 500 BDP pamostas Uldaman un dibina Ironforge. Dzer joprojām kā akmens.",
             "Earthen, made by the titans. In 2,500 BDP they wake in Uldaman and found Ironforge. Still drink like stone."),
      credit=f"Earthen statue; Kurdran ({CR})",
      notes=T("Dwarfi ir earthen pēcteči, kurus pārveidoja Curse of Flesh. Pamostas Uldaman, migrē uz rietumiem, dibina Khaz Modan un Ironforge un palīdz gnomiem uzcelt Gnomeregan.",
              "Dwarves descend from earthen changed by the Curse of Flesh. They wake in Uldaman, migrate west, found Khaz Modan and Ironforge, and help the gnomes build Gnomeregan."))

    S("pair", a=("mechagnome", "Mechagnome"), b=("gnome", T("Gnoms", "Gnome")),
      title=T("Gnomi: roboti, kas aizmirsa", "Gnomes: robots who forgot"),
      text=T("3 000 BDP Curse of Flesh. Aiziet uz Dun Morogh un aizmirst, kas bija.", "3,000 BDP, the Curse of Flesh. They move to Dun Morogh and forget what they were."),
      credit=f"Mimiron; Muck Plumber ({CR})",
      notes=T("Fakts: Curse of Flesh skar Uldaman mechagnomes, tie kļūst par gnomiem, aiziet uz Dun Morogh un aizmirst savu izcelsmi. Tāpēc viņi visu laiku kaut ko būvē: zemapziņa.",
              "Fact: the Curse of Flesh strikes the mechagnomes of Uldaman; they become gnomes, move to Dun Morogh and forget their origins. That is why they never stop building things: the subconscious."))

    S("portrait", img="night_elf", title=T("Night Elves: troļļi, kas pārcēlās", "Night Elves: trolls who moved"),
      text=T("~15 000 BDP no Dark Trolls pie Well of Eternity. Nemirstīgi līdz Third War. Tagad atkal mirstīgi.",
             "~15,000 BDP, from dark trolls at the Well of Eternity. Immortal until the Third War. Mortal again now."),
      credit=f"Malfurion, Tyrande, Illidan ({CR})",
      notes=T("Pēc Sundering Night Elves iestāda Nordrassil uz Mount Hyjal un kļūst nemirstīgi. Third War laikā viņi upurē World Tree pret Archimonde un nemirstību zaudē.",
              "After the Sundering the Night Elves plant Nordrassil on Mount Hyjal and become immortal. In the Third War they sacrifice the World Tree against Archimonde and lose their immortality."))

    S("full", img="skyborne", title=T("Skyborne: troļļi, kas aizlidoja", "Skyborne: trolls who flew away"),
      text=T("Highborne bēgļi no Eldre'Thalas. ~7 000 gadu uz salas Skywall. Tikko atgriezās, un dažiem bērniem āda jau ir zila.",
             "Highborne refugees from Eldre'Thalas. ~7,000 years on an island in Skywall. Just came back, and some of their children are born blue."),
      credit=f"Skyborne key art ({CR})", side="right",
      notes=T("WoW Forever jaunā rase, shen'dorei. Shal'nan nemiernieki bēg no Prince Tortheldrin Eldre'Thalas (tagad Dire Maul, Feralas), vēja gari paceļ Zephras Isle uz Skywall. Kad gari pazūd, sala sāk brukt. High Order (Highborne magisteru pēcteči) iet pie Alliance un Kirin Tor, Windshapers (kaldorei pilsoņu pēcteči) pie Horde un Earthen Ring. Ciltskokā: troļļi → Night Elves → Skyborne.",
              "WoW Forever’s new race, the shen'dorei. The Shal'nan's rebels flee Prince Tortheldrin’s Eldre'Thalas (now Dire Maul, Feralas), and the wind spirits lift Zephras Isle into Skywall. When the spirits vanish, the island starts to fall apart. The High Order (descended from Highborne magisters) join the Alliance and the Kirin Tor, the Windshapers (descended from kaldorei citizens) the Horde and the Earthen Ring. On the family tree: trolls → Night Elves → Skyborne."))

    S("full", img="gorgrond", title=T("Orki: no Gorgrond alām", "Orcs: out of the caves of Gorgrond"),
      text=T("~800 BDP Draenor. Šamaņi, klani, tad dēmonu asinis. Azeroth: 25 gadi.",
             "~800 BDP on Draenor. Shamans, clans, then demon blood. On Azeroth: 25 years."),
      credit=f"Gorgrond concept art ({CR})",
      notes=T("Orki iznāk no Gorgrond alām un izplatās pa Draenor; Shadowmoon klans iemācās šamanismu. Vēlāk Burning Legion caur Gul'dan dod viņiem dēmonu asinis, un caur Dark Portal viņi ienāk Azeroth gadā 0.",
              "The orcs emerge from the caverns of Gorgrond and spread across Draenor; the Shadowmoon clan learns shamanism. Later the Burning Legion, through Gul'dan, gives them demon blood, and they enter Azeroth through the Dark Portal in year 0."))

    S("pair", a=("jungle_troll", "Jungle troll"), b=("darkspear_tribe", "Darkspear"),
      title=T("Troļļi: tie paši, kas vienmēr", "Trolls: the same as ever"),
      text=T("Darkspear ir Gurubashi impērijas atzars. Izraidīti, nonāk Echo Isles un iet kopā ar Thrall.",
             "The Darkspear are an offshoot of the Gurubashi empire. Driven out, they reach the Echo Isles and go with Thrall."),
      credit=f"Jungle troll; Darkspear crest ({CR})",
      notes=T("Vienīgā WoW Forever rase, kas nav ne pārbūvēta, ne atbraukusi. ~20 000 gadu Azerotā.",
              "The only WoW Forever race that was neither rebuilt nor imported. ~20,000 years on Azeroth."))

    S("pair", a=("yaungol", "Yaungol"), b=("tauren", "Tauren"),
      title=T("Tauren: yaungol, kas palika", "Tauren: yaungol who stayed"),
      text=T("~12 000 BDP centrālajā Kalimdor. Ragi palika. Thrall viņus satiek Mulgore.",
             "~12,000 BDP in central Kalimdor. Kept the horns. Thrall meets them in Mulgore."),
      credit=f"Yaungol; Cairne ({CR})",
      notes=T("Laika līnija: 12 200–12 000 BDP yaungol klejo pa centrālo Kalimdor Cenarius vadībā; no viņiem izveidojas tauren. Pēc Sundering daļa nonāk Pandaria (yaungol) un Northrend (taunka).",
              "Timeline: 12,200–12,000 BDP the yaungol roam central Kalimdor under Cenarius; the tauren descend from them. After the Sundering some end up in Pandaria (yaungol) and Northrend (taunka)."))

    S("pair", a=("plague_of_undeath", "Plague of Undeath"), b=("forsaken", "Forsaken"),
      title=T("Undead: cilvēki, tikai miruši", "Undead: humans, only dead"),
      text=T("Lordaeron cilvēki, Plague ~20 ADP. Sylvanas atbrīvo 22 ADP. Tātad: vrykul mazmazmazbērni.",
             "The humans of Lordaeron, Plague around 20 ADP. Freed by Sylvanas in 22 ADP. So: great-great-great-grandchildren of the vrykul."),
      credit=f"Plague of Undeath; Mistress of Mixtures ({CR})",
      notes=T("Scourge ar Plague of Undeath iznīcina Lordaeron. Sylvanas atbrīvo daļu nemirušo no Lich King, un viņi apmetas zem Lordaeron drupām: Undercity. Antropomorfoloģiski Undead ir cilvēki, kas ir vrykul, kas ir titānu radījumi.",
              "The Scourge destroys Lordaeron with the Plague of Undeath. Sylvanas frees some of the undead from the Lich King, and they settle under the ruins of Lordaeron: the Undercity. Anthropomorphologically, the Undead are humans, who are vrykul, who are titan creations."))

    S("chart", title=T("WoW Forever rasu izcelsme", "Where the WoW Forever races come from"), svg=svg_origins(),
      note=T("Deviņas rases, četras saknes. Trīs no deviņām ir troļļi.", "Nine races, four roots. Three of the nine are trolls."),
      notes=T("Pēdējais slaids pirms avotiem. Ja kāds vēl strīdas, nospied M un parādi karti.",
              "The last slide before the credits. If anyone still argues, press M and show the map."))

    S("credits", lede=T("Visas bildes: © Blizzard Entertainment, no warcraft.wiki.gg, izmantotas privātam vakaram. "
                        "Datumi: Warcraft wiki laika līnija (pēc „World of Warcraft: Chronicle”); Skyborne: Warcraft wiki un Blizzard. Grafiki: autora.",
                        "All pictures: © Blizzard Entertainment, from warcraft.wiki.gg, used for a private evening. "
                        "Dates: the Warcraft wiki timeline (after “World of Warcraft: Chronicle”); Skyborne: Warcraft wiki and Blizzard. Charts: the author."))


for lang in ("lv", "en"):
    set_lang(lang)
    slides()
    build(T("Kur pazuda laiks?", "Where Did the Time Go?"),
          T("Azerotas rasu sociālantropomorfoloģisks pētījums.", "A socio-anthropomorphological study of the races of Azeroth."),
          "img/zandalari_troll.jpg", theme="azeroth", map_data=map_data())

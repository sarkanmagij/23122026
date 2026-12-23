# Divi stāsti

Tīmekļa prezentācijas vakaram. Sākumlapā (`index.html`) var izvēlēties vienu no diviem stāstiem:

- **Saņoka piedzīvojumi** (`/sanoks/`): satīra par to, kā Puškins 1837. gadā tikai izlikās miris un kļuva par Aleksandru Dimā. Bildes: Wikimedia Commons (autori un licences pēdējā slaidā).
- **Kur pazuda laiks?** (`/laiks/`): Azerotas rasu sociālantropomorfoloģisks pētījums. Troļļi Azerotā ir ~20 000 gadu, orki 25. Bildes © Blizzard Entertainment, tāpēc šī daļa ir aiz paroles (`middleware.js`).

**Vadība:** ← → (arī atstarpe, PageUp/PageDown un klikšķinātājs), F pilnekrāns, N runātāja piezīmes, M karte ar laika līniju, L valoda (LV/EN), cipars + Enter: uz konkrētu slaidu. Telefonā: velc pa kreisi vai pa labi.

**Valodas:** katrai prezentācijai ir `index.html` (LV) un `en.html` (EN); teksti skriptos ir `T("latviski", "in English")`.

**Rediģēšana:** saturs ir `scripts/sanoks.py` un `scripts/laiks.py` (viens `S(...)` uz slaidu), kopīgā mašīna `scripts/deck.py`, izskats `scripts/template.html`. Pēc izmaiņām palaid `python3 scripts/sanoks.py` vai `python3 scripts/laiks.py`.

Fonti: Newsreader un Familjen Grotesk, SIL Open Font License (`fonts/OFL.txt`). Izkārtojums veidots ar [taste-skill](https://github.com/leonxlnx/taste-skill).

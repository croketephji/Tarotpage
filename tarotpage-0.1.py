import os

# ===== CONFIG =====
IMAGE_FOLDER = "kaarten"   # map waar de jpg's in staan
OUTPUT_FILE = "reading.html"

# ===== KAART DATA + ALIASSEN =====
cards = {
    1:  {"file": "01_le_bateleur.jpg", "aliases": ["1", "i", "bateleur", "magician", "magiër", "goochelaar"]},
    2:  {"file": "02_la_papesse.jpg", "aliases": ["2", "ii", "papesse", "high priestess", "hogepriesteres", "pausin"]},
    3:  {"file": "03_limperatrise.jpg", "aliases": ["3", "iii", "imperatrice", "empress", "keizerin"]},
    4:  {"file": "04_lempereur.jpg", "aliases": ["4", "iv", "empereur", "emperor", "keizer"]},
    5:  {"file": "05_le_pape.jpg", "aliases": ["5", "v", "pape", "hierophant", "pope", "paus"]},
    6:  {"file": "06_lamoureux.jpg", "aliases": ["6", "vi", "amoureux", "lovers", "geliefden", "lover", "geliefde"]},
    7:  {"file": "07_le_charior.jpg", "aliases": ["7", "vii", "chariot", "zegewagen", "strijdkar", "strijdwagen"]},
    8:  {"file": "08_justice.jpg", "aliases": ["8", "viii", "justice", "gerechtigheid"]},
    9:  {"file": "09_lermite.jpg", "aliases": ["9", "ix", "ermite", "hermit", "kluizenaar", "heremiet"]},
    10: {"file": "10_la_roue_de_fortune.jpg", "aliases": ["10", "x", "roue", "wheel", "rad", "wheel of fortune", "rad van fortuin"]},
    11: {"file": "11_la_force.jpg", "aliases": ["11", "xi", "force", "kracht"]},
    12: {"file": "12_le_pendu.jpg", "aliases": ["12", "xii", "pendu", "hanged man", "gehangen man", "gehangene"]},
    13: {"file": "13.jpg", "aliases": ["13", "xiii", "mort", "death", "dood", "nameless card", "naamloze kaart"]},
    14: {"file": "14_tenperance.jpg", "aliases": ["14", "xiv", "temperance", "gematigdheid"]},
    15: {"file": "15_le_diable.jpg", "aliases": ["15", "xv", "diable", "devil", "duivel"]},
    16: {"file": "16_la_maison_dieu.jpg", "aliases": ["16", "xvi", "maison dieu", "tower", "toren", "huize van god", "house of god", "godshuis"]},
    17: {"file": "17_lestoille.jpg", "aliases": ["17", "xvii", "étoile", "star", "ster"]},
    18: {"file": "18_la_lune.jpg", "aliases": ["18", "xviii", "lune", "moon", "maan"]},
    19: {"file": "19_le_soleil.jpg", "aliases": ["19", "xix", "soleil", "sun", "zon"]},
    20: {"file": "20_le_jugement.jpg", "aliases": ["20", "xx", "jugement", "judgement", "oordeel"]},
    21: {"file": "21_le_monde.jpg", "aliases": ["21", "xxi", "monde", "world", "wereld"]},
    22: {"file": "22_le_mat.jpg", "aliases": ["22", "0", "xxii", "mat", "fool", "dwaas"]},
}

# Maak alias lookup
alias_lookup = {}
for number, data in cards.items():
    for alias in data["aliases"]:
        alias_lookup[alias.lower()] = data["file"]

# ===== INPUT =====
print("Geef drie kaarten (bijv: 1, hermit, zon):")
input_str = input(">> ")
inputs = [x.strip().lower() for x in input_str.split(",")]

if len(inputs) != 3:
    print("Je moet exact drie kaarten invoeren.")
    exit()

selected_files = []

for name in inputs:
    if name not in alias_lookup:
        print(f"Onbekende kaart: {name}")
        exit()
    selected_files.append(alias_lookup[name])

# ===== HTML GENEREREN MET KLIK-OM-DRAAIEN =====
html = f"""
<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8">
<title>Tarot Reading</title>

<style>
body {{
    margin: 0;
    padding: 0;
    background: #f8f5ee;
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh;
}}

:root {{
    --card-width: 300px;
    --gap-width: calc(var(--card-width) * 0.078);
}}

.container {{
    display: flex;
    gap: var(--gap-width);
}}

.card {{
    width: var(--card-width);
    cursor: pointer;
}}

.card img {{
    width: 100%;
    height: auto;
    display: block;
}}
</style>
</head>

<body>

<div class="container">

    <div class="card" onclick="flipCard(this)">
        <img src="{IMAGE_FOLDER}/dos.jpg"
             data-front="{IMAGE_FOLDER}/{selected_files[0]}"
             data-flipped="false">
    </div>

    <div class="card" onclick="flipCard(this)">
        <img src="{IMAGE_FOLDER}/dos.jpg"
             data-front="{IMAGE_FOLDER}/{selected_files[1]}"
             data-flipped="false">
    </div>

    <div class="card" onclick="flipCard(this)">
        <img src="{IMAGE_FOLDER}/dos.jpg"
             data-front="{IMAGE_FOLDER}/{selected_files[2]}"
             data-flipped="false">
    </div>

</div>

<script>
function flipCard(cardDiv) {{
    const img = cardDiv.querySelector("img");

    if (img.dataset.flipped === "false") {{
        img.src = img.dataset.front;
        img.dataset.flipped = "true";
    }}
}}
</script>

</body>
</html>
"""

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(html)

print(f"Klaar! Webpagina opgeslagen als: {OUTPUT_FILE}")

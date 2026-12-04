import os
import urllib.request
from PIL import Image, ImageDraw, ImageFont

# 1. Création des dossiers si nécessaires
os.makedirs("docs", exist_ok=True)
os.makedirs("temp_fonts", exist_ok=True)

# 2. Téléchargement des polices identiques à meteopanel.yaml
FONTS = {
    "roboto_bold": "https://github.com/googlefonts/roboto/raw/main/src/hinted/Roboto-Bold.ttf",
    "roboto_med": "https://github.com/googlefonts/roboto/raw/main/src/hinted/Roboto-Medium.ttf",
    "roboto_reg": "https://github.com/googlefonts/roboto/raw/main/src/hinted/Roboto-Regular.ttf",
    "mdi": "https://raw.githubusercontent.com/Templarian/MaterialDesign-Webfont/v7.4.47/fonts/materialdesignicons-webfont.ttf",
}

paths = {}
for name, url in FONTS.items():
    dest = f"temp_fonts/{name}.ttf"
    if not os.path.exists(dest):
        print(f"Téléchargement de {name}...")
        urllib.request.urlretrieve(url, dest)
    paths[name] = dest

# Chargement des tailles exactes définies dans meteopanel.yaml
font_title = ImageFont.truetype(paths["roboto_bold"], 20)
font_body = ImageFont.truetype(paths["roboto_med"], 18)
font_feels = ImageFont.truetype(paths["roboto_med"], 15)
font_small = ImageFont.truetype(paths["roboto_reg"], 13)
font_temp_big = ImageFont.truetype(paths["roboto_bold"], 74)
font_temp_sm = ImageFont.truetype(paths["roboto_bold"], 22)

icon_big = ImageFont.truetype(paths["mdi"], 76)
icon_sm = ImageFont.truetype(paths["mdi"], 32)
icon_xs = ImageFont.truetype(paths["mdi"], 20)

# Codes Material Design Icons (identiques à meteopanel.yaml)
ICON_SUNNY = "\U000F0599"
ICON_PARTLY_CLOUDY = "\U000F0595"
ICON_CLOUDY = "\U000F0590"
ICON_RAINY = "\U000F0597"
ICON_POURING = "\U000F0596"

ICON_WINDY = "\U000F059D"
ICON_HUMIDITY = "\U000F058E"
ICON_PRESSURE = "\U000F029A"

W, H = 400, 300
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


def render_screen(filename, title_left, feels_text, footer_left, columns):
    img = Image.new("RGB", (W, H), WHITE)
    draw = ImageDraw.Draw(img)

    # --- BARRE SUPÉRIEURE (y=0..36) ---
    draw.rectangle([0, 0, W, 36], fill=BLACK)
    draw.text((10, 18), title_left, font=font_title, fill=WHITE, anchor="lm")
    draw.text((W - 10, 18), "13:35", font=font_title, fill=WHITE, anchor="rm")

    # --- MÉTÉO ACTUELLE (top_layer) ---
    draw.text((16, 56), ICON_PARTLY_CLOUDY, font=icon_big, fill=BLACK)
    draw.text((112, 48), "11°", font=font_temp_big, fill=BLACK)
    draw.text((114, 128), feels_text, font=font_feels, fill=BLACK)

    # Vent, Humidité et Pression avec icônes dédiées
    draw.text((266, 56), ICON_WINDY, font=icon_xs, fill=BLACK)
    draw.text((292, 56), "14 km/h", font=font_body, fill=BLACK)

    draw.text((266, 88), ICON_HUMIDITY, font=icon_xs, fill=BLACK)
    draw.text((292, 88), "68%", font=font_body, fill=BLACK)

    draw.text((266, 120), ICON_PRESSURE, font=icon_xs, fill=BLACK)
    draw.text((292, 120), "1015 hPa", font=font_body, fill=BLACK)

    # --- SÉPARATEURS ---
    draw.rectangle([0, 166, W, 168], fill=BLACK)
    for x_sep in [99, 199, 299]:
        draw.rectangle([x_sep, 174, x_sep + 2, 276], fill=BLACK)

    # --- COLONNES DE PRÉVISIONS ---
    col_starts = [0, 101, 201, 301]
    for i, col in enumerate(columns):
        cx = col_starts[i] + 49  # Centre de la colonne (largeur 98)
        draw.text((cx, 184), col["top"], font=font_body, fill=BLACK, anchor="mm")
        draw.text((cx, 212), col["icon"], font=icon_sm, fill=BLACK, anchor="mm")
        draw.text((cx, 242), col["temp"], font=font_temp_sm, fill=BLACK, anchor="mm")
        draw.text((cx, 266), col["pop"], font=font_body, fill=BLACK, anchor="mm")

    # --- PIED DE PAGE ---
    draw.text((8, H - 2), footer_left, font=font_small, fill=BLACK, anchor="lb")
    draw.text((W - 8, H - 2), "Upd 13:35", font=font_small, fill=BLACK, anchor="rb")

    output_path = os.path.join("docs", filename)
    img.save(output_path, "JPEG", quality=95)
    print(f"Aperçu généré avec succès : {output_path}")


# 3. Définition des 6 vues (3 en Français + 3 en Anglais)
pages = [
    # --- VERSION FRANÇAISE ---
    {
        "filename": "screen_12h.jpg",
        "title_left": "Courbevoie",
        "feels_text": "Ressenti 9°",
        "footer_left": "Vue 12h (pas 3h)",
        "columns": [
            {"top": "16:00", "icon": ICON_PARTLY_CLOUDY, "temp": "12°", "pop": "10%"},
            {"top": "19:00", "icon": ICON_CLOUDY, "temp": "9°", "pop": "20%"},
            {"top": "22:00", "icon": ICON_RAINY, "temp": "8°", "pop": "65%"},
            {"top": "01:00", "icon": ICON_POURING, "temp": "7°", "pop": "80%"},
        ],
    },
    {
        "filename": "screen_4h.jpg",
        "title_left": "Courbevoie (4h)",
        "feels_text": "Ressenti 9°",
        "footer_left": "Vue 4h (pas 1h)",
        "columns": [
            {"top": "14:00", "icon": ICON_PARTLY_CLOUDY, "temp": "11°", "pop": "5%"},
            {"top": "15:00", "icon": ICON_PARTLY_CLOUDY, "temp": "12°", "pop": "10%"},
            {"top": "16:00", "icon": ICON_PARTLY_CLOUDY, "temp": "12°", "pop": "10%"},
            {"top": "17:00", "icon": ICON_CLOUDY, "temp": "11°", "pop": "15%"},
        ],
    },
    {
        "filename": "screen_4d.jpg",
        "title_left": "Courbevoie (4j)",
        "feels_text": "Ressenti 9°",
        "footer_left": "Vue 4j (J+1..J+4)",
        "columns": [
            {"top": "Sam", "icon": ICON_RAINY, "temp": "11/6°", "pop": "70%"},
            {"top": "Dim", "icon": ICON_PARTLY_CLOUDY, "temp": "10/4°", "pop": "20%"},
            {"top": "Lun", "icon": ICON_SUNNY, "temp": "12/5°", "pop": "0%"},
            {"top": "Mar", "icon": ICON_CLOUDY, "temp": "9/3°", "pop": "30%"},
        ],
    },
    # --- ENGLISH VERSION ---
    {
        "filename": "screen_en_12h.jpg",
        "title_left": "London",
        "feels_text": "Feels 9°",
        "footer_left": "View 12h (step 3h)",
        "columns": [
            {"top": "16:00", "icon": ICON_PARTLY_CLOUDY, "temp": "12°", "pop": "10%"},
            {"top": "19:00", "icon": ICON_CLOUDY, "temp": "9°", "pop": "20%"},
            {"top": "22:00", "icon": ICON_RAINY, "temp": "8°", "pop": "65%"},
            {"top": "01:00", "icon": ICON_POURING, "temp": "7°", "pop": "80%"},
        ],
    },
    {
        "filename": "screen_en_4h.jpg",
        "title_left": "London (4h)",
        "feels_text": "Feels 9°",
        "footer_left": "View 4h (step 1h)",
        "columns": [
            {"top": "14:00", "icon": ICON_PARTLY_CLOUDY, "temp": "11°", "pop": "5%"},
            {"top": "15:00", "icon": ICON_PARTLY_CLOUDY, "temp": "12°", "pop": "10%"},
            {"top": "16:00", "icon": ICON_PARTLY_CLOUDY, "temp": "12°", "pop": "10%"},
            {"top": "17:00", "icon": ICON_CLOUDY, "temp": "11°", "pop": "15%"},
        ],
    },
    {
        "filename": "screen_en_4d.jpg",
        "title_left": "London (4d)",
        "feels_text": "Feels 9°",
        "footer_left": "View 4d (D+1..D+4)",
        "columns": [
            {"top": "Sat", "icon": ICON_RAINY, "temp": "11/6°", "pop": "70%"},
            {"top": "Sun", "icon": ICON_PARTLY_CLOUDY, "temp": "10/4°", "pop": "20%"},
            {"top": "Mon", "icon": ICON_SUNNY, "temp": "12/5°", "pop": "0%"},
            {"top": "Tue", "icon": ICON_CLOUDY, "temp": "9/3°", "pop": "30%"},
        ],
    },
]

if __name__ == "__main__":
    for p in pages:
        render_screen(p["filename"], p["title_left"], p["feels_text"], p["footer_left"], p["columns"])

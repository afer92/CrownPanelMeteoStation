import math
import os
import urllib.request
from PIL import Image, ImageDraw, ImageFont

# 1. Création des dossiers si nécessaires
os.makedirs("docs", exist_ok=True)
os.makedirs("temp_fonts", exist_ok=True)

# 2. Reconstruction dynamique des URLs complètes des polices
gh_parts = ("https:", "", "github.com", "googlefonts", "roboto", "raw", "main", "src", "hinted")
cdn_parts = ("https:", "", "cdn.jsdelivr.net", "npm", "@mdi", "font@7.4.47", "fonts")

FONTS = {
    "roboto_bold": "/".join(gh_parts + ("Roboto-Bold.ttf",)),
    "roboto_med": "/".join(gh_parts + ("Roboto-Medium.ttf",)),
    "roboto_reg": "/".join(gh_parts + ("Roboto-Regular.ttf",)),
    "mdi": "/".join(cdn_parts + ("materialdesignicons-webfont.ttf",)),
}

paths = {}
for name, url in FONTS.items():
    dest = f"temp_fonts/{name}.ttf"
    if not os.path.exists(dest):
        print(f"Téléchargement de {name} depuis {url}...")
        urllib.request.urlretrieve(url, dest)
    paths[name] = dest

# Chargement des tailles exactes définies dans CrownPanelMeteoStation.yaml
font_title = ImageFont.truetype(paths["roboto_bold"], 20)
font_body = ImageFont.truetype(paths["roboto_med"], 18)
font_feels = ImageFont.truetype(paths["roboto_med"], 15)
font_small = ImageFont.truetype(paths["roboto_reg"], 13)
font_temp_big = ImageFont.truetype(paths["roboto_bold"], 74)
font_temp_sm = ImageFont.truetype(paths["roboto_bold"], 22)

icon_big = ImageFont.truetype(paths["mdi"], 76)
icon_sm = ImageFont.truetype(paths["mdi"], 32)
icon_xs = ImageFont.truetype(paths["mdi"], 20)

# Codes Material Design Icons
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
FW_VERSION = "v1.3.0"


def draw_wind_compass(draw, x, y, wind_deg):
    """Dessine la boussole 30x30px centrée sur (14.5, 14.5)."""
    draw.ellipse([x, y, x + 29, y + 29], outline=BLACK, width=3)

    rad = math.radians(wind_deg + 180.0)
    s = math.sin(rad)
    c = -math.cos(rad)

    cx = x + 14.5
    cy = y + 14.5

    p0 = (round(cx - 8.5 * s), round(cy - 8.5 * c))
    p1 = (round(cx + 8.5 * s), round(cy + 8.5 * c))
    p2 = (round(cx + 2.5 * s - 5.5 * c), round(cy + 2.5 * c + 5.5 * s))
    p4 = (round(cx + 2.5 * s + 5.5 * c), round(cy + 2.5 * c - 5.5 * s))

    draw.line([p0, p1], fill=BLACK, width=3)
    draw.line([p2, p1, p4], fill=BLACK, width=3)


def draw_battery_gauge(draw, bat_pct):
    """Dessine la jauge batterie LVGL (BOTTOM_MID x=-18, 28x12 + plot 3x6 + '%' + '!')."""
    pct = max(0.0, min(100.0, float(bat_pct)))

    # Cadre 28x12 (BOTTOM_MID, x: -18, y: -4 -> x0 = 200 - 18 - 14 = 168)
    x0 = W // 2 - 18 - 14
    y0 = H - 4 - 12
    x1 = x0 + 27
    y1 = y0 + 11
    draw.rounded_rectangle([x0, y0, x1, y1], radius=2, outline=BLACK, width=2)

    fill_w = round(pct * 20.0 / 100.0)
    if pct > 0.0 and fill_w < 1:
        fill_w = 1
    if fill_w > 0:
        fx0 = x0 + 4
        fy0 = y0 + 4
        draw.rectangle([fx0, fy0, fx0 + fill_w - 1, fy0 + 3], fill=BLACK)

    # Plot positif 3x6 (BOTTOM_MID, x: -2, y: -7 -> cx = 198)
    cx_cap = W // 2 - 2
    cap_x0 = cx_cap - 1
    cap_y0 = H - 7 - 6
    draw.rectangle([cap_x0, cap_y0, cap_x0 + 2, cap_y0 + 5], fill=BLACK)

    # Pourcentage (BOTTOM_LEFT, x: 204, y: -2)
    draw.text((204, H - 2), f"{round(pct)}%", font=font_small, fill=BLACK, anchor="lb")

    # Alerte batterie faible (BOTTOM_LEFT, x: 242, y: -2)
    if pct <= 20.0:
        draw.text((242, H - 2), "!", font=font_small, fill=BLACK, anchor="lb")


def render_screen(
    filename,
    title_left,
    feels_text,
    footer_left,
    footer_date,
    columns,
    wind_deg=225,
    cur_icon=ICON_PARTLY_CLOUDY,
    cur_precip=0.0,
    bat_pct=75,
    fw_version=FW_VERSION,
):
    img = Image.new("RGB", (W, H), WHITE)
    draw = ImageDraw.Draw(img)

    # --- BARRE SUPÉRIEURE (y=0..36) ---
    draw.rectangle([0, 0, W, 36], fill=BLACK)
    draw.text((10, 18), title_left, font=font_title, fill=WHITE, anchor="lm")
    # Version discrète alignée à droite juste avant l'heure
    draw.text((328, 18), fw_version, font=font_small, fill=WHITE, anchor="rm")
    draw.text((W - 8, 18), "13:35", font=font_title, fill=WHITE, anchor="rm")

    # --- MÉTÉO ACTUELLE (top_layer) ---
    draw.text((16, 56), cur_icon, font=icon_big, fill=BLACK)
    if cur_precip > 0.05:
        draw.text((14, 136), f"{cur_precip:.1f} mm/h", font=font_small, fill=BLACK)

    draw.text((112, 48), "11°", font=font_temp_big, fill=BLACK)
    draw.text((114, 128), feels_text, font=font_feels, fill=BLACK)

    # Vent + Boussole graphique, Humidité et Pression
    draw.text((248, 56), ICON_WINDY, font=icon_xs, fill=BLACK)
    draw.text((274, 56), "14 km/h", font=font_body, fill=BLACK)
    draw_wind_compass(draw, 364, 50, wind_deg)

    draw.text((254, 88), ICON_HUMIDITY, font=icon_xs, fill=BLACK)
    draw.text((280, 88), "68%", font=font_body, fill=BLACK)

    draw.text((254, 120), ICON_PRESSURE, font=icon_xs, fill=BLACK)
    draw.text((280, 120), "1015 hPa", font=font_body, fill=BLACK)

    # --- SÉPARATEURS ---
    draw.rectangle([0, 166, W, 168], fill=BLACK)
    draw.rectangle([99, 174, 101, 276], fill=BLACK)
    draw.rectangle([199, 174, 201, 276], fill=BLACK)
    draw.rectangle([299, 174, 301, 276], fill=BLACK)

    # --- COLONNES DE PRÉVISIONS ---
    col_starts = [0, 101, 201, 301]
    for i, col in enumerate(columns):
        cx = col_starts[i] + 49
        draw.text((cx, 184), col["top"], font=font_body, fill=BLACK, anchor="mm")
        draw.text((cx, 212), col["icon"], font=icon_sm, fill=BLACK, anchor="mm")
        draw.text((cx, 242), col["temp"], font=font_temp_sm, fill=BLACK, anchor="mm")

        precip = col.get("precip", 0.0)
        if precip >= 0.1:
            pop_text = f"{col['pop']} • {precip:.1f}mm"
            draw.text((cx, 266), pop_text, font=font_small, fill=BLACK, anchor="mm")
        else:
            draw.text((cx, 266), col["pop"], font=font_body, fill=BLACK, anchor="mm")

    # --- PIED DE PAGE ---
    draw.text((8, H - 2), footer_left, font=font_small, fill=BLACK, anchor="lb")
    draw_battery_gauge(draw, bat_pct)
    draw.text((255, H - 2), footer_date, font=font_small, fill=BLACK, anchor="lb")
    draw.text((W - 8, H - 2), "Upd 13:35", font=font_small, fill=BLACK, anchor="rb")

    output_path = os.path.join("docs", filename)
    img.save(output_path, "JPEG", quality=95)
    print(f"Aperçu généré avec succès : {output_path}")

# 3. Définition des 6 vues (3 en Français + 3 en Anglais)
pages = [
    {
        "filename": "screen_12h.jpg",
        "title_left": "Bordeaux",
        "feels_text": "Ressenti 9°",
        "footer_left": "Vue 12h (pas 3h)",
        "footer_date": "Sam 26/12",
        "wind_deg": 225,
        "cur_icon": ICON_PARTLY_CLOUDY,
        "cur_precip": 0.0,
        "bat_pct": 90,
        "columns": [
            {"top": "16:00", "icon": ICON_PARTLY_CLOUDY, "temp": "12°", "pop": "10%"},
            {"top": "19:00", "icon": ICON_CLOUDY, "temp": "9°", "pop": "20%"},
            {"top": "22:00", "icon": ICON_RAINY, "temp": "8°", "pop": "65%", "precip": 0.8},
            {"top": "01:00", "icon": ICON_POURING, "temp": "7°", "pop": "80%", "precip": 2.4},
        ],
    },
    {
        "filename": "screen_4h.jpg",
        "title_left": "Bordeaux",
        "feels_text": "Ressenti 9°",
        "footer_left": "Vue 4h (pas 1h)",
        "footer_date": "Sam 26/12",
        "wind_deg": 225,
        "cur_icon": ICON_PARTLY_CLOUDY,
        "cur_precip": 0.0,
        "bat_pct": 60,
        "columns": [
            {"top": "14:00", "icon": ICON_PARTLY_CLOUDY, "temp": "11°", "pop": "5%"},
            {"top": "15:00", "icon": ICON_PARTLY_CLOUDY, "temp": "12°", "pop": "10%"},
            {"top": "16:00", "icon": ICON_PARTLY_CLOUDY, "temp": "12°", "pop": "10%"},
            {"top": "17:00", "icon": ICON_CLOUDY, "temp": "11°", "pop": "15%"},
        ],
    },
    {
        "filename": "screen_4d.jpg",
        "title_left": "Bordeaux",
        "feels_text": "Ressenti 9°",
        "footer_left": "Vue 4j (J+1..J+4)",
        "footer_date": "Sam 26/12",
        "wind_deg": 225,
        "cur_icon": ICON_PARTLY_CLOUDY,
        "cur_precip": 0.0,
        "bat_pct": 15,
        "columns": [
            {"top": "Dim", "icon": ICON_RAINY, "temp": "11/6°", "pop": "70%", "precip": 4.2},
            {"top": "Lun", "icon": ICON_PARTLY_CLOUDY, "temp": "10/4°", "pop": "20%"},
            {"top": "Mar", "icon": ICON_SUNNY, "temp": "12/5°", "pop": "0%"},
            {"top": "Mer", "icon": ICON_CLOUDY, "temp": "9/3°", "pop": "30%"},
        ],
    },
    {
        "filename": "screen_en_12h.jpg",
        "title_left": "London",
        "feels_text": "Feels 9°",
        "footer_left": "View 12h (step 3h)",
        "footer_date": "Sat 12/26",
        "wind_deg": 270,
        "cur_icon": ICON_RAINY,
        "cur_precip": 1.2,
        "bat_pct": 100,
        "columns": [
            {"top": "16:00", "icon": ICON_PARTLY_CLOUDY, "temp": "12°", "pop": "10%"},
            {"top": "19:00", "icon": ICON_CLOUDY, "temp": "9°", "pop": "20%"},
            {"top": "22:00", "icon": ICON_RAINY, "temp": "8°", "pop": "65%", "precip": 0.8},
            {"top": "01:00", "icon": ICON_POURING, "temp": "7°", "pop": "80%", "precip": 2.4},
        ],
    },
    {
        "filename": "screen_en_4h.jpg",
        "title_left": "London",
        "feels_text": "Feels 9°",
        "footer_left": "View 4h (step 1h)",
        "footer_date": "Sat 12/26",
        "wind_deg": 270,
        "cur_icon": ICON_RAINY,
        "cur_precip": 1.2,
        "bat_pct": 50,
        "columns": [
            {"top": "14:00", "icon": ICON_RAINY, "temp": "11°", "pop": "60%", "precip": 0.5},
            {"top": "15:00", "icon": ICON_PARTLY_CLOUDY, "temp": "12°", "pop": "10%"},
            {"top": "16:00", "icon": ICON_PARTLY_CLOUDY, "temp": "12°", "pop": "10%"},
            {"top": "17:00", "icon": ICON_CLOUDY, "temp": "11°", "pop": "15%"},
        ],
    },
    {
        "filename": "screen_en_4d.jpg",
        "title_left": "London",
        "feels_text": "Feels 9°",
        "footer_left": "View 4d (D+1..D+4)",
        "footer_date": "Sat 12/26",
        "wind_deg": 270,
        "cur_icon": ICON_RAINY,
        "cur_precip": 1.2,
        "bat_pct": 15,
        "columns": [
            {"top": "Sun", "icon": ICON_RAINY, "temp": "11/6°", "pop": "70%", "precip": 4.2},
            {"top": "Mon", "icon": ICON_PARTLY_CLOUDY, "temp": "10/4°", "pop": "20%"},
            {"top": "Tue", "icon": ICON_SUNNY, "temp": "12/5°", "pop": "0%"},
            {"top": "Wed", "icon": ICON_CLOUDY, "temp": "9/3°", "pop": "30%"},
        ],
    },
]

if __name__ == "__main__":
    for p in pages:
        render_screen(
            p["filename"],
            p["title_left"],
            p["feels_text"],
            p["footer_left"],
            p["footer_date"],
            p["columns"],
            p["wind_deg"],
            p["cur_icon"],
            p["cur_precip"],
            p.get("bat_pct", 75),
        )

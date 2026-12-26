# 🌦️ CrownPanel Meteo Station (ESPHome + LVGL)

[![GitHub Release](https://img.shields.io/github/v/release/afer92/CrownPanelMeteoStation)](https://github.com/afer92/CrownPanelMeteoStation/releases)
[![Web Installer](https://img.shields.io/badge/Web%20Installer-ESP%20Web%20Tools-blue)](https://afer92.github.io/CrownPanelMeteoStation/)
[![ESPHome CI](https://img.shields.io/github/actions/workflow/status/afer92/CrownPanelMeteoStation/ci.yml?branch=main&label=ESPHome%20CI)](https://github.com/afer92/CrownPanelMeteoStation/actions/workflows/ci.yml)
[![ESPHome](https://img.shields.io/badge/ESPHome-2026.11-grey)](https://esphome.io)
[![License](https://img.shields.io/badge/GPL%20v3-grey)](https://github.com/afer92/CrownPanelMeteoStation/blob/main/LICENSE)

📋 **[Changelog (EN)](CHANGELOG.md)** | **[Changelog (FR)](CHANGELOG.fr.md)** | 🤝 **[Contributing](CONTRIBUTING.md)**

[🇫🇷 Version Française](#-version-française) | [🇬🇧 English Version](#-english-version)

| Vue 12h (pas 3h) | Vue 4h (pas 1h) | Vue 4j (J+1..J+4) |
| :---: | :---: | :---: |
| ![Vue 12h](docs/screen_12h.jpg) | ![Vue 4h](docs/screen_4h.jpg) | ![Vue 4j](docs/screen_4d.jpg) |

---

## 🇫🇷 Version Française

### 📑 Sommaire
1. [📋 Présentation](#1--présentation)
2. [✨ Fonctionnalités](#2--fonctionnalités)
3. [🔌 Brochage & Contrôles Matériels (ESP32-S3)](#3--brochage--contrôles-matériels-esp32-s3)
4. [🚀 Installation Rapide en un Clic (Web Flasher)](#4--installation-rapide-en-un-clic-web-flasher)
5. [⚙️ Installation Manuelle (Compilation ESPHome)](#5-️-installation-manuelle-compilation-esphome)
6. [🙏 Crédits](#6--crédits)

### 1. 📋 Présentation
Ce projet permet de transformer un écran **Elecrow CrowPanel ESP32-S3 E-Paper 4.2" (400×300 px)** en une station météo connectée et autonome sous **ESPHome** avec interface graphique **LVGL**. Les données météorologiques sont récupérées directement via l'API **OpenWeatherMap (One Call 3.0)**.

### 2. ✨ Fonctionnalités

* **Trois vues météo navigables** :
  * **Vue 12h** : Prévisions par pas de 3 heures (`+3h`, `+6h`, `+9h`, `+12h`) avec probabilité et cumul de précipitations (`mm`).
  * **Vue 4h** : Prévisions horaires détaillées (`+1h`, `+2h`, `+3h`, `+4h`) avec probabilité et cumul de précipitations (`mm`).
  * **Vue 4j** : Tendances sur 4 jours (`J+1` à `J+4`) avec températures min/max, probabilité et cumul journalier de précipitations (`mm`).
* **Météo actuelle complète (`top_layer` commun)** :
  * Barre supérieure affichant le nom de la ville, le **numéro de version du firmware** (`v1.3.0`) et l'heure actuelle.
  * Icône météo dynamique (jour/nuit), température actuelle, **température ressentie** (`Ressenti` / `Feels`) et débit de précipitations actuel (`mm/h`) affiché automatiquement en cas de pluie ou de neige.
  * Vitesse du vent (`km/h`) accompagnée d'une **boussole vectorielle dynamique** indiquant la direction du vent, taux d'humidité (`%`) et **pression atmosphérique** (`hPa`).
  * Pied de page complet avec vue active, jauge graphique et pourcentage de batterie, **date courte localisée** (`Sam 26/12` / `Sat 12/26`) et heure de dernière mise à jour (`Upd HH:MM`).
* **Interface bilingue (Français / English)** : Basculement à la volée depuis Home Assistant (jours de la semaine, format de date, titres et pieds de page).
* **Gestion intelligente de l'énergie (`deep_sleep`)** :
  * Réveil périodique configurable (5 à 240 minutes) pour maximiser l'autonomie sur batterie.
  * Mode maintenance OTA pilotable depuis Home Assistant (`input_boolean.ota_mod_crow`) pour bloquer la mise en veille lors des mises à jour.
* **Configuration dynamique sans recompilation** : Modification de la ville, de la clé API, des coordonnées GPS, de la langue et de la durée de veille directement depuis Home Assistant.

### 3. 🔌 Brochage & Contrôles Matériels (ESP32-S3)

| Composant | Fonction | Broche (GPIO) | Action / Rôle |
| :--- | :--- | :--- | :--- |
| **Écran e-Paper** | Alimentation (`epd_power`) | `GPIO 7` | Contrôle matériel de l'alimentation écran |
| | `MOSI` (SPI) | `GPIO 11` | Données SPI |
| | `CLK` (SPI) | `GPIO 12` | Horloge SPI |
| | `CS` | `GPIO 45` | Chip Select |
| | `DC` | `GPIO 46` | Data / Command |
| | `RESET` | `GPIO 47` | Réinitialisation écran |
| | `BUSY` | `GPIO 48` | État d'occupation écran |
| **Boutons & Encodeur** | Bouton Back | `GPIO 1` | **Appui court** : Vue précédente |
| | Bouton Menu | `GPIO 2` | **Veille** : Réveil & MAJ • **Appui court** : Vue suivante • **Appui long (>1s)** : Rafraîchissement complet écran |
| | Encodeur Pin B | `GPIO 4` | Navigation rotative |
| | Bouton Confirm | `GPIO 5` | **Appui court** : Actualisation météo immédiate |
| | Encodeur Pin A | `GPIO 6` | Navigation rotative |
| **Batterie (ADC)** | Tension batterie (`bat_adc_pin`) | `GPIO 8` | Mesure via pont diviseur `1/2` (`multiply: 2.0`) |

### 4. 🚀 Installation Rapide en un Clic (Web Flasher)
Flashez le firmware directement depuis votre navigateur (**Chrome** ou **Edge**) sans aucune compilation requise :

👉 **[Ouvrir l'installeur Web (ESP Web Tools)](https://afer92.github.io/CrownPanelMeteoStation/)**

1. Connectez votre **CrowPanel 4.2"** en USB-C et cliquez sur **Installer le firmware (USB)**.
2. Configurez votre réseau Wi-Fi directement via la fenêtre USB (*Improv Serial*) ou via le point d'accès **`CrowPanel Fallback`** (mot de passe : `crowpanel123`, page `http://192.168.4.1`).
3. Ajoutez l'appareil dans **Home Assistant** (*Paramètres > Appareils et services > ESPHome*) en utilisant la clé de chiffrement API par défaut :
   ```text
   MDEyMzQ1Njc4OWFiY2RlZjAxMjM0NTY3ODlhYmNkZWY=
   ```
4. Renseignez votre **Nom de ville**, **Clé API OpenWeatherMap**, **Latitude**, **Longitude**, choisissez la **Langue d'affichage** (`Français` / `English`) et ajustez si besoin la **Durée de veille** dans la section *Configuration* de l'appareil.

### 🔋 Mode Batterie & Maintenance (Deep Sleep)

Le firmware est optimisé pour fonctionner sur batterie en **veille profonde (`Deep Sleep`)**, offrant **~20 à 25 jours d'autonomie** sur une cellule LiPo `3000 mAh`, tout en restant utilisable en continu sur secteur :
* **Cycle automatique jour / nuit & protection batterie faible :**
  * **Journée (`06h30` – `00h00`, tension `≥ 3,60 V`) :** La station se réveille toutes les **30 minutes** (réglable de **5 à 240 minutes** via le curseur *Durée de veille* dans Home Assistant), récupère la météo, rafraîchit l'écran e-Paper puis coupe son alimentation (`~8 à 10 s` d'activité).
  * **Nuit (`00h00` – `06h30`, tension `≥ 3,60 V`) :** Passage automatique en veille prolongée de **120 minutes** (2 heures) pour maximiser l'autonomie sans réveils inutiles.
  * **Batterie faible (`< 3,60 V`) :** Passage automatique en mode économie extrême avec une veille de **360 minutes** (6 heures).
  * **Batterie critique (`< 3,50 V`) :** Affichage de l'alerte `!` sur l'écran, coupure de l'alimentation écran/Wi-Fi et passage en **veille profonde prolongée (`45 jours`)** afin d'éviter toute décharge profonde ; seul un appui sur le bouton **Menu** ou le branchement d'un chargeur réveille l'appareil.
* **Réveil manuel :** Appuyez sur le **bouton Menu (`GPIO 2`)** à tout moment (de jour comme de nuit) pour réveiller l'écran et forcer une mise à jour immédiate.
* **Maintenir l'écran éveillé (Mises à jour OTA / Utilisation sur secteur) :**
  1. Dans **Home Assistant**, allez dans *Paramètres > Appareils et services > Entrées > + Créer une entrée > Interrupteur*.
  2. Nommez-le **`ota_mod_crow`** (identifiant : `input_boolean.ota_mod_crow`).
  3. Activez cet interrupteur sur **ON** avant de réveiller l'appareil (via le bouton **Menu**) : la station restera connectée indéfiniment et actualisera automatiquement la météo selon la *Durée de veille* configurée. Repassez-le sur **OFF** pour qu'elle se rendorme immédiatement.

#### Mesure stabilisée du niveau de batterie (`GPIO 8` & Mémoire RTC)

Le pourcentage s'appuie sur un pont diviseur `1/2` (`multiply: 2.0`) relié à `GPIO 8` (`bat_adc_pin`) via le connecteur d'extension latéral `2×10`. Afin d'éliminer les chutes de tension liées aux pics de consommation du Wi-Fi et du rafraîchissement e-Paper :
* **Mesure au repos (`on_boot`) :** L'échantillonnage ADC (`30` échantillons) est exécuté dès le démarrage, **avant** la mise sous tension de l'écran (`epd_power`) et la connexion Wi-Fi.
* **Lissage persistant en mémoire RTC (`rtc_weather.h`) :** La dernière tension filtrée est conservée durant le *Deep Sleep* (`RTC_DATA_ATTR`). Un filtre monotone décroissant plafonne chaque variation à `-0,02 V` par cycle pour absorber le bruit thermique de l'ADC, tout en réagissant instantanément lors du branchement d'un chargeur (saut `> +0,25 V`).
* **Résultat mesuré (`v1.2.11`) :** Élimination des oscillations de 5 à 8 % (observées jusqu'au `11/12` 20h) au profit d'une courbe régulière et strictement décroissante (`~7–8 % / jour` sur une cellule `3000 mAh`).

| Évolution du niveau de batterie avant et après filtrage RTC |
| :---: |
| ![Stabilisation batterie RTC](docs/battery_stabilization.png) |


| Schéma de câblage batterie | Brochage du connecteur `2×10` |
| :---: | :---: |
| ![Schéma de câblage batterie](docs/schema_alim.jpg) | ![Connecteur 10 points](docs/hardware_overview_of_4.2_inch_ESP32_HMI_E-paper_Display.jpg) |

* **Fichiers haute résolution :** [Schéma d'alimentation](docs/schema_alim.jpg) • [Connecteur `2×10`](docs/hardware_overview_of_4.2_inch_ESP32_HMI_E-paper_Display.jpg)
* **Choix des résistances du pont diviseur `1/2` (à 4,2 V) :**

| Résistances (`R1` / `R2`) | Fuite permanente en veille | Perte mensuelle | Condensateur (`GPIO 8` – `GND`) | Recommandation |
| :--- | :---: | :---: | :---: | :--- |
| `100 kΩ` + `100 kΩ` (`1 %`) | `~21 µA` | `~15 mAh` | Optionnel (`100 nF` conseillé) | Simple mais consommation permanente évitable |
| **`470 kΩ` + `470 kΩ` (`1 %`)** | **`~4,5 µA`** | **`~3,2 mAh`** | **`100 nF` (`0,1 µF`) requis** | **Choix idéal** : excellent équilibre autonomie / précision |
| `1 MΩ` + `1 MΩ` (`1 %`) | `~2,1 µA` | `~1,5 mAh` | `100 nF` (`0,1 µF`) obligatoire | Fuite minimale, mais plus sensible à l'humidité du PCB |

* **Composants recommandés :**
  * **2 résistances de `470 kΩ` (tolérance `1 %`)** : limite la fuite de courant permanente en veille à **~4,5 µA** (~3,2 mAh/mois).
  * **1 condensateur céramique de `100 nF` (0,1 µF)** placé entre `GPIO 8` et `GND` : indispensable avec des résistances élevées pour stabiliser la lecture de l'ADC lors de l'échantillonnage.
* **Sécurité & Calibration :** Ne jamais dépasser **3,3 V** sur `GPIO 8`. Ajuster le facteur `multiply` au multimètre sur une cellule LiPo chargée (~4,18 V) selon la formule : `multiply = 2.0 × (V_multimètre / V_ESPHome)`.

##### Brochage du connecteur d'extension `2×10` (20 broches)

| Rangée | Colonne gauche | Colonne droite | Remarques |
| :---: | :--- | :--- | :--- |
| **1** | `GPIO 3` *(Pin 1)* | **`GPIO 8`** *(Pin 20 — ADC batterie)* | `GPIO 3` est une broche de strapping ; `GPIO 8` est libre |
| **2** | `GPIO 9` *(Pin 2)* | `GPIO 14` *(Pin 19)* | Broches libres |
| **3** | `GPIO 15` *(Pin 3)* | `GPIO 16` *(Pin 18)* | Broches libres |
| **4** | `GPIO 17` *(Pin 4)* | `GPIO 18` *(Pin 17)* | Broches libres |
| **5** | `GPIO 19` *(Pin 5)* | `GPIO 20` *(Pin 16)* | Bus USB OTG (`D-` / `D+`) |
| **6** | `GPIO 21` *(Pin 6)* | `GPIO 38` *(Pin 15)* | Broches libres |
| **7** | `GND` *(Pin 7)* | `3V3` *(Pin 14)* | Masse & Alimentation 3,3 V |
| **8** | `GND` *(Pin 8)* | `3V3` *(Pin 13)* | Masse & Alimentation 3,3 V |
| **9** | `GND` *(Pin 9)* | `3V3` *(Pin 12)* | Masse & Alimentation 3,3 V |
| **10** | `GND` *(Pin 10)* | `3V3` *(Pin 11)* | Masse & Alimentation 3,3 V |
### 5. ⚙️ Installation Manuelle (Compilation ESPHome)

#### Prérequis
* Un module **[Elecrow CrowPanel ESP32-S3 E-Paper 4.2"](https://www.elecrow.com/crowpanel-esp32-4-2-e-paper-hmi-display-with-400-300-resolution-black-white-color-driven-by-spi-interface.html)** (`4.20in-v1.2`).
* Une installation **ESPHome** (module complémentaire Home Assistant ou ligne de commande).
* Une clé API **OpenWeatherMap** avec accès à **One Call API 3.0**.

#### Configuration du fichier `secrets.yaml`
Créez ou complétez votre fichier `secrets.yaml` dans votre répertoire ESPHome avec les variables suivantes :

```yaml
wifi_ssid: "Votre_Nom_WiFi"
wifi_password: "Votre_Mot_De_Passe_WiFi"

api_key: "Votre_Cle_API_ESPHome"
ota_password: "Votre_Mot_De_Passe_OTA"

# Configuration OpenWeatherMap
owm_api_key: "Votre_Cle_API_OpenWeatherMap"
owm_lat: "48.8966"   # Latitude de votre ville
owm_lon: "2.2567"    # Longitude de votre ville
```

#### Flashage & Personnalisation dans Home Assistant
1. Téléchargez le fichier [`meteopanel.yaml`](meteopanel.yaml) et ajustez si besoin la valeur initiale de `city_name` en haut du fichier.
2. Compilez et téléversez le firmware sur votre CrowPanel via USB lors du premier flashage (les mises à jour suivantes pourront se faire en OTA).
3. Une fois ajouté dans **Home Assistant**, modifiez vos paramètres météo et la langue d'affichage à tout moment depuis la section *Configuration* de l'appareil sans recompiler.

### 6. 🙏 Crédits
* Basé sur le composant externe LVGL pour CrowPanel : [ESPBoards/esphome-lvgl-crowpanel-epaper-5.79-4.2](https://github.com/ESPBoards/esphome-lvgl-crowpanel-epaper-5.79-4.2).
* Icônes météo issues de [Material Design Icons](https://pictogrammers.com/library/mdi/).

---

## 🇬🇧 English Version

| 12h View (step 3h) | 4h View (step 1h) | 4d View (D+1..D+4) |
| :---: | :---: | :---: |
| ![12h View](docs/screen_en_12h.jpg) | ![4h View](docs/screen_en_4h.jpg) | ![4d View](docs/screen_en_4d.jpg) |

### 📑 Table of Contents
1. [📋 Overview](#1--overview)
2. [✨ Features](#2--features)
3. [🔌 Hardware Pinout & Controls (ESP32-S3)](#3--hardware-pinout--controls-esp32-s3)
4. [🚀 One-Click Quick Install (Web Flasher)](#4--one-click-quick-install-web-flasher)
5. [⚙️ Manual Setup (ESPHome Compile)](#5-️-manual-setup-esphome-compile)
6. [🙏 Credits](#6--credits)

### 1. 📋 Overview
This project turns an **Elecrow CrowPanel ESP32-S3 4.2" E-Paper display (400×300 px)** into a standalone smart weather station powered by **ESPHome** and **LVGL**. Weather data is fetched directly from the **OpenWeatherMap (One Call 3.0)** API.

### 2. ✨ Features

* **Three Navigable Forecast Views**:
  * **12h View**: 3-hour step forecast (`+3h`, `+6h`, `+9h`, `+12h`) with precipitation probability and volume (`mm`).
  * **4h View**: Hourly detailed forecast (`+1h`, `+2h`, `+3h`, `+4h`) with precipitation probability and volume (`mm`).
  * **4d View**: 4-day outlook (`D+1` to `D+4`) with min/max temperatures, precipitation probability, and daily volume (`mm`).
* **Comprehensive Current Weather (`top_layer`)**:
  * Top bar displaying the city name, **firmware version** (`v1.3.0`), and current time.
  * Dynamic day/night weather icon, current temperature, **feels-like temperature** (`Ressenti` / `Feels`), and current precipitation rate (`mm/h`) automatically shown during rain or snow.
  * Wind speed (`km/h`) paired with a **dynamic vector compass** showing wind direction, humidity (`%`), and **atmospheric pressure** (`hPa`).
  * Detailed footer with active view label, graphical battery gauge and percentage, **localized short date** (`Sam 26/12` / `Sat 12/26`), and last update timestamp (`Upd HH:MM`).
* **Bilingual UI (French / English)**: Switch dynamically from Home Assistant (weekday names, date format, headers, and footer labels).
* **Smart Power Management (`deep_sleep`)**:
  * Configurable wake-up interval (5 to 240 minutes) to maximize battery life.
  * OTA maintenance mode controlled from Home Assistant (`input_boolean.ota_mod_crow`) to prevent sleep during firmware updates.
* **Dynamic Configuration without Recompiling**: Update city name, API key, GPS coordinates, language, and sleep duration directly from Home Assistant.

### 3. 🔌 Hardware Pinout & Controls (ESP32-S3)

| Component | Function | Pin (GPIO) | Action / Role |
| :--- | :--- | :--- | :--- |
| **E-Paper Display** | Power Enable (`epd_power`) | `GPIO 7` | Display hardware power control |
| | `MOSI` (SPI) | `GPIO 11` | SPI Data |
| | `CLK` (SPI) | `GPIO 12` | SPI Clock |
| | `CS` | `GPIO 45` | Chip Select |
| | `DC` | `GPIO 46` | Data / Command |
| | `RESET` | `GPIO 47` | Display Reset |
| | `BUSY` | `GPIO 48` | Display Busy Status |
| **Buttons & Encoder** | Back Button | `GPIO 1` | **Short press**: Previous view |
| | Menu Button | `GPIO 2` | **Sleep**: Wakeup & refresh • **Short press**: Next view • **Long press (>1s)**: Full display refresh |
| | Rotary Encoder Pin B | `GPIO 4` | Rotary navigation |
| | Confirm Button | `GPIO 5` | **Short press**: Immediate weather refresh |
| | Rotary Encoder Pin A | `GPIO 6` | Rotary navigation |
| **Battery (ADC)** | Battery voltage (`bat_adc_pin`) | `GPIO 8` | Measured via `1/2` voltage divider (`multiply: 2.0`) |

### 4. 🚀 One-Click Quick Install (Web Flasher)
Flash the firmware directly from your browser (**Chrome** or **Edge**) with no compilation required:

👉 **[Open the Web Installer (ESP Web Tools)](https://afer92.github.io/CrownPanelMeteoStation/)**

1. Connect your **CrowPanel 4.2"** via USB-C and click **Install Firmware (USB)**.
2. Configure your Wi-Fi network directly through the USB prompt (*Improv Serial*) or via the **`CrowPanel Fallback`** access point (password: `crowpanel123`, page `http://192.168.4.1`).
3. Add the device in **Home Assistant** (*Settings > Devices & services > ESPHome*) using the default API encryption key:
   ```text
   MDEyMzQ1Njc4OWFiY2RlZjAxMjM0NTY3ODlhYmNkZWY=
   ```
4. Enter your **City Name**, **OpenWeatherMap API Key**, **Latitude**, **Longitude**, select the **Display Language** (`Français` / `English`), and adjust the **Sleep Duration** if needed under the device's *Configuration* section.

### 🔋 Battery Mode & Maintenance (Deep Sleep)

The firmware is optimized for battery operation using **Deep Sleep**, delivering **~20–25 days of battery life** on a `3000 mAh` LiPo cell, while remaining fully usable continuously on mains power:
* **Automatic Day / Night Schedule & Low-Battery Protection:**
  * **Daytime (`06:30` – `00:00`, voltage `≥ 3.60 V`):** The station wakes up every **30 minutes** (adjustable from **5 to 240 minutes** via the *Sleep Duration* slider in Home Assistant), fetches weather data, refreshes the e-Paper display, and cuts power (`~8–10 s` active window).
  * **Nighttime (`00:00` – `06:30`, voltage `≥ 3.60 V`):** Automatically switches to an extended **120-minute** (2-hour) sleep interval to maximize battery life without unnecessary wake-ups.
  * **Low Battery (`< 3.60 V`):** Automatically enters extreme power-saving mode with a **360-minute** (6-hour) deep sleep interval.
  * **Critical Battery (`< 3.50 V`):** Displays the `!` warning indicator, cuts display/Wi-Fi power, and enters **extended deep sleep (`45 days`)** to protect the LiPo cell from over-discharge; only pressing the **Menu** button or plugging in a charger will wake the device.
* **Manual Wake-Up:** Press the **Menu button (`GPIO 2`)** at any time (day or night) to wake the screen and trigger an immediate update.
* **Keep Awake Mode (OTA Updates / Mains Power):**
  1. In **Home Assistant**, go to *Settings > Devices & services > Helpers > + Create Helper > Toggle*.
  2. Name it **`ota_mod_crow`** (entity ID: `input_boolean.ota_mod_crow`).
  3. Turn this toggle **ON** before waking the device (via the **Menu** button): the station will stay connected indefinitely and refresh weather data automatically according to the configured *Sleep Duration*. Turn it back **OFF** to put it back to sleep immediately.

#### Stabilized Battery Level Measurement (`GPIO 8` & RTC Memory)

The battery percentage relies on a `1/2` voltage divider (`multiply: 2.0`) wired to `GPIO 8` (`bat_adc_pin`) via the side `2×10` expansion header. To eliminate voltage sags caused by Wi-Fi and e-Paper refresh spikes:
* **Idle Boot Measurement (`on_boot`):** ADC sampling (`30` samples) runs at the very beginning of boot, **before** powering on the display (`epd_power`) or connecting to Wi-Fi.
* **Persistent RTC Smoothing (`rtc_weather.h`):** The last filtered voltage is retained across *Deep Sleep* cycles (`RTC_DATA_ATTR`). A monotonic downward filter caps each drop at `-0.02 V` per cycle to absorb ADC thermal noise while reacting immediately when a charger is plugged in (`> +0.25 V` jump).
* **Measured Result (`v1.2.11`):** Eliminated 5–8% sawtooth oscillations (visible up to `11/12` 20:00) in favor of a smooth, strictly downward curve (`~7–8% / day` on a `3000 mAh` cell).

| Battery Level Curve Before and After RTC Filtering |
| :---: |
| ![RTC Battery Stabilization](docs/battery_stabilization.png) |

| Battery Wiring Diagram | `2×10` Header Pinout |
| :---: | :---: |
| ![Battery Wiring Diagram](docs/schema_alim.jpg) | ![10-Pin Expansion Header](docs/hardware_overview_of_4.2_inch_ESP32_HMI_E-paper_Display.jpg) |

* **High-resolution files:** [Power Schematic](docs/schema_alim.jpg) • [`2×10` Header Pinout](docs/hardware_overview_of_4.2_inch_ESP32_HMI_E-paper_Display.jpg)
* **Voltage Divider `1/2` Resistor Selection (at 4.2 V):**

| Resistors (`R1` / `R2`) | Standby Leakage Current | Monthly Loss | Capacitor (`GPIO 8` – `GND`) | Recommendation |
| :--- | :---: | :---: | :---: | :--- |
| `100 kΩ` + `100 kΩ` (`1 %`) | `~21 µA` | `~15 mAh` | Optional (`100 nF` recommended) | Simple, but avoidable continuous drain |
| **`470 kΩ` + `470 kΩ` (`1 %`)** | **`~4.5 µA`** | **`~3.2 mAh`** | **`100 nF` (`0.1 µF`) required** | **Ideal choice**: best balance of battery life & accuracy |
| `1 MΩ` + `1 MΩ` (`1 %`) | `~2.1 µA` | `~1.5 mAh` | `100 nF` (`0.1 µF`) mandatory | Minimal leakage, but more sensitive to PCB humidity |

* **Recommended Components:**
  * **2 × `470 kΩ` resistors (`1 %` tolerance):** Limits permanent standby current leakage to **~4.5 µA** (~3.2 mAh/month).
  * **1 × `100 nF` (0.1 µF) ceramic capacitor** between `GPIO 8` and `GND`: Essential with high-value resistors to stabilize ADC sampling.
* **Safety & Calibration:** Never exceed **3.3 V** on `GPIO 8`. Calibrate the `multiply` factor using a multimeter on a charged LiPo cell (~4.18 V) with: `multiply = 2.0 × (V_multimeter / V_ESPHome)`.

##### `2×10` Expansion Header Pinout (20 pins)

| Row | Left Column | Right Column | Notes |
| :---: | :--- | :--- | :--- |
| **1** | `GPIO 3` *(Pin 1)* | **`GPIO 8`** *(Pin 20 — Battery ADC)* | `GPIO 3` is a strapping pin; `GPIO 8` is safe |
| **2** | `GPIO 9` *(Pin 2)* | `GPIO 14` *(Pin 19)* | Free GPIOs |
| **3** | `GPIO 15` *(Pin 3)* | `GPIO 16` *(Pin 18)* | Free GPIOs |
| **4** | `GPIO 17` *(Pin 4)* | `GPIO 18` *(Pin 17)* | Free GPIOs |
| **5** | `GPIO 19` *(Pin 5)* | `GPIO 20` *(Pin 16)* | Native USB OTG (`D-` / `D+`) |
| **6** | `GPIO 21` *(Pin 6)* | `GPIO 38` *(Pin 15)* | Free GPIOs |
| **7** | `GND` *(Pin 7)* | `3V3` *(Pin 14)* | Ground & 3.3 V rail |
| **8** | `GND` *(Pin 8)* | `3V3` *(Pin 13)* | Ground & 3.3 V rail |
| **9** | `GND` *(Pin 9)* | `3V3` *(Pin 12)* | Ground & 3.3 V rail |
| **10** | `GND` *(Pin 10)* | `3V3` *(Pin 11)* | Ground & 3.3 V rail |

### 5. ⚙️ Manual Setup (ESPHome Compile)

#### Prerequisites
* An **[Elecrow CrowPanel ESP32-S3 E-Paper 4.2"](https://www.elecrow.com/crowpanel-esp32-4-2-e-paper-hmi-display-with-400-300-resolution-black-white-color-driven-by-spi-interface.html)** board (`4.20in-v1.2`).
* A working **ESPHome** setup (Home Assistant add-on or CLI).
* An **OpenWeatherMap** API key subscribed to **One Call API 3.0**.

#### Configure `secrets.yaml`
Add the following entries to your ESPHome `secrets.yaml` file:

```yaml
wifi_ssid: "Your_WiFi_SSID"
wifi_password: "Your_WiFi_Password"

api_key: "Your_ESPHome_API_Encryption_Key"
ota_password: "Your_OTA_Password"

# OpenWeatherMap Configuration
owm_api_key: "Your_OpenWeatherMap_API_Key"
owm_lat: "48.8966"   # Your city latitude
owm_lon: "2.2567"    # Your city longitude
```

#### Flashing & Customization in Home Assistant
1. Download [`meteopanel.yaml`](meteopanel.yaml) and optionally set the initial `city_name` substitution at the top of the file.
2. Compile and flash the firmware via USB for the initial setup (subsequent updates can be done wirelessly via OTA).
3. Once added to **Home Assistant**, update your weather settings and display language anytime directly from the device's *Configuration* section without recompiling.

### 6. 🙏 Credits
* Based on the CrowPanel LVGL external component: [ESPBoards/esphome-lvgl-crowpanel-epaper-5.79-4.2](https://github.com/ESPBoards/esphome-lvgl-crowpanel-epaper-5.79-4.2).
* Weather icons by [Material Design Icons](https://pictogrammers.com/library/mdi/).

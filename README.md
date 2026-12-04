# 🌦️ CrownPanel Meteo Station (ESPHome + LVGL)

[![GitHub Release](https://img.shields.io/github/v/release/afer92/CrownPanelMeteoStation)](https://github.com/afer92/CrownPanelMeteoStation/releases)
[![ESPHome CI](https://img.shields.io/github/actions/workflow/status/afer92/CrownPanelMeteoStation/ci.yml?branch=main&label=ESPHome%20CI)](https://github.com/afer92/CrownPanelMeteoStation/actions/workflows/ci.yml)
[![ESPHome](https://img.shields.io/badge/ESPHome-2026.11-grey)](https://esphome.io)
[![License](https://img.shields.io/badge/GPL%20v3-grey)](https://github.com/afer92/CrownPanelMeteoStation/blob/main/LICENSE)

[🇫🇷 Version Française](#-version-française) | [🇬🇧 English Version](#-english-version)

![Aperçu de la Station Météo e-Paper / Crown Panel Meteo Station](docs/screen_fr.jpg)

---

## 🇫🇷 Version Française

### 📑 Sommaire
1. [📋 Présentation](#1--présentation)
2. [✨ Fonctionnalités](#2--fonctionnalités)
3. [🔌 Brochage Matériel (ESP32-S3)](#3--brochage-matériel-esp32-s3)
4. [🚀 Installation Rapide en un Clic (Web Flasher)](#4--installation-rapide-en-un-clic-web-flasher)
5. [⚙️ Installation Manuelle (Compilation ESPHome)](#5-️-installation-manuelle-compilation-esphome)
6. [🙏 Crédits](#6--crédits)

### 1. 📋 Présentation
Ce projet permet de transformer un écran **Elecrow CrowPanel ESP32-S3 E-Paper 4.2" (400×300 px)** en une station météo connectée et autonome sous **ESPHome** avec interface graphique **LVGL**. Les données météorologiques sont récupérées directement via l'API **OpenWeatherMap (One Call 3.0)**.

### 2. ✨ Fonctionnalités
* **Météo en temps réel :** Température actuelle, icône météo dynamique (jour/nuit), vitesse du vent (km/h) et taux d'humidité.
* **Prévisions horaires :** Affichage sur 4 colonnes des prévisions à `+3h, +6h, +9h et +12h` ou `+1h, +2h, +3h et +4h` ou `J+1 à J+4` (heure, icône, température et probabilité de précipitation).
* **Configuration dynamique dans Home Assistant :** Modification directe du nom de la ville, des coordonnées GPS (`latitude` / `longitude`) et de la clé API OpenWeatherMap depuis l'interface Home Assistant après le premier flashage, sans recompiler le firmware (sauvegarde persistante en mémoire flash).
* **Navigation multi-pages (LVGL) :** Bascule entre la page météo principale et une page horloge grand format via les boutons physiques.
* **Contrôles physiques :**
  * **Bouton Menu (appui court) :** Page suivante.
  * **Bouton Menu (`GPIO 2`) :** Réveille la station (en mode veille) puis fait défiler les pages (appui court) ou force un rafraîchissement complet de l'écran (appui long > 1s en mode éveillé).
  * **Bouton Back :** Page précédente.
  * **Bouton Confirm (encodeur rotatif) :** Mise à jour manuelle immédiate des données météo.
* **Maintenance automatique :** Rafraîchissement complet automatique programmé chaque nuit à 03h00.

### 3. 🔌 Brochage Matériel (ESP32-S3)

| Composant | Fonction | Broche (GPIO) |
| :--- | :--- | :--- |
| **Écran e-Paper** | Alimentation (`epd_power`) | `GPIO 7` |
| | `MOSI` (SPI) | `GPIO 11` |
| | `CLK` (SPI) | `GPIO 12` |
| | `CS` | `GPIO 45` |
| | `DC` | `GPIO 46` |
| | `RESET` | `GPIO 47` |
| | `BUSY` | `GPIO 48` |
| **Boutons & Encodeur** | Bouton Back | `GPIO 1` |
| | Bouton Menu | `GPIO 2` |
| | Encodeur Pin B | `GPIO 4` |
| | Bouton Confirm | `GPIO 5` |
| | Encodeur Pin A | `GPIO 6` |

### 4. 🚀 Installation Rapide en un Clic (Web Flasher)
Flashez le firmware directement depuis votre navigateur (**Chrome** ou **Edge**) sans aucune compilation requise :

👉 **[Ouvrir l'installeur Web (ESP Web Tools)](https://afer92.github.io/CrownPanelMeteoStation/)**

1. Connectez votre **CrowPanel 4.2"** en USB-C et cliquez sur **Installer le firmware (USB)**.
2. Configurez votre réseau Wi-Fi directement via la fenêtre USB (*Improv Serial*) ou via le point d'accès **`CrowPanel Fallback`** (mot de passe : `crowpanel123`, page `http://192.168.4.1`).
3. Ajoutez l'appareil dans **Home Assistant** (*Paramètres > Appareils et services > ESPHome*) en utilisant la clé de chiffrement API par défaut :
   ```text
   MDEyMzQ1Njc4OWFiY2RlZjAxMjM0NTY3ODlhYmNkZWY=
   ```
4. Renseignez votre **Nom de ville**, **Clé API OpenWeatherMap**, **Latitude**, **Longitude** et ajustez si besoin la **Durée de veille** dans la section *Configuration* de l'appareil.

### 🔋 Mode Batterie & Maintenance (Deep Sleep)

Le firmware est optimisé pour fonctionner sur batterie en **veille profonde (`Deep Sleep`)**, tout en restant utilisable en continu sur secteur :
* **Cycle automatique configurable :** Par défaut, la station se réveille toutes les **30 minutes**, récupère la météo, rafraîchit l'écran e-Paper puis coupe son alimentation (`~8 à 12 s` d'activité). Cet intervalle est réglable de **5 à 240 minutes** directement depuis Home Assistant via le curseur **Durée de veille**.
* **Réveil manuel :** Appuyez sur le **bouton Menu (`GPIO 2`)** pour réveiller l'écran et forcer une mise à jour immédiate.
* **Maintenir l'écran éveillé (Mises à jour OTA / Utilisation sur secteur) :**
  1. Dans **Home Assistant**, allez dans *Paramètres > Appareils et services > Entrées > + Créer une entrée > Interrupteur*.
  2. Nommez-le **`ota_mod_crow`** (identifiant : `input_boolean.ota_mod_crow`).
  3. Activez cet interrupteur sur **ON** avant de réveiller l'appareil (via le bouton **Menu**) : la station restera connectée indéfiniment et actualisera automatiquement la météo selon la *Durée de veille* configurée. Repassez-le sur **OFF** pour qu'elle se rendorme immédiatement.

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
3. Une fois ajouté dans **Home Assistant**, modifiez vos paramètres météo à tout moment depuis la section *Configuration* de l'appareil sans recompiler.

### 6. 🙏 Crédits
* Basé sur le composant externe LVGL pour CrowPanel : [ESPBoards/esphome-lvgl-crowpanel-epaper-5.79-4.2](https://github.com/ESPBoards/esphome-lvgl-crowpanel-epaper-5.79-4.2).
* Icônes météo issues de [Material Design Icons](https://pictogrammers.com/library/mdi/).

---

## 🇬🇧 English Version

![Overview of the e-Paper Weather Station / Crown Panel Meteo Station](docs/screen_uk.jpg)

### 📑 Table of Contents
1. [📋 Overview](#1--overview)
2. [✨ Features](#2--features)
3. [🔌 Hardware Pinout (ESP32-S3)](#3--hardware-pinout-esp32-s3)
4. [🚀 One-Click Quick Install (Web Flasher)](#4--one-click-quick-install-web-flasher)
5. [⚙️ Manual Setup (ESPHome Compile)](#5-️-manual-setup-esphome-compile)
6. [🙏 Credits](#6--credits)

### 1. 📋 Overview
This project turns an **Elecrow CrowPanel ESP32-S3 4.2" E-Paper display (400×300 px)** into a standalone smart weather station powered by **ESPHome** and **LVGL**. Weather data is fetched directly from the **OpenWeatherMap (One Call 3.0)** API.

### 2. ✨ Features
* **Real-time Weather:** Current temperature, dynamic day/night weather icon, wind speed (km/h), and humidity percentage.
* **Hourly Forecast:** 4-column forecast for `+3h, +6h, +9h, and +12h` or `+1h, +2h, +3h, and +4h` or `day+1 / day+4` (time, weather icon, temperature, and probability of precipitation).
* **Runtime Configuration in Home Assistant:** Change the city name, GPS coordinates (`latitude` / `longitude`), and OpenWeatherMap API key directly from the Home Assistant UI after the initial flash without recompiling the firmware (persistently stored in flash memory).
* **Multi-page LVGL UI:** Switch between the main weather dashboard and a large full-screen clock using the physical buttons.
* **Hardware Controls:**
  * **Menu Button (short press):** Next page.
  * **Menu Button (`GPIO 2`):** Wakes up the station from deep sleep, then navigates pages on a short press or triggers a full e-Paper refresh on a long press (> 1s) when awake.
  * **Back Button:** Previous page.
  * **Confirm Button (rotary encoder):** Trigger an immediate manual weather refresh.
* **Scheduled Maintenance:** Automatic full-screen refresh every night at 03:00 AM.

### 3. 🔌 Hardware Pinout (ESP32-S3)

| Component | Function | Pin (GPIO) |
| :--- | :--- | :--- |
| **E-Paper Display** | Power Enable (`epd_power`) | `GPIO 7` |
| | `MOSI` (SPI) | `GPIO 11` |
| | `CLK` (SPI) | `GPIO 12` |
| | `CS` | `GPIO 45` |
| | `DC` | `GPIO 46` |
| | `RESET` | `GPIO 47` |
| | `BUSY` | `GPIO 48` |
| **Buttons & Encoder** | Back Button | `GPIO 1` |
| | Menu Button | `GPIO 2` |
| | Rotary Encoder Pin B | `GPIO 4` |
| | Confirm Button | `GPIO 5` |
| | Rotary Encoder Pin A | `GPIO 6` |

### 4. 🚀 One-Click Quick Install (Web Flasher)
Flash the firmware directly from your desktop browser (**Chrome** or **Edge**) with zero compilation required:

👉 **[Open Web Installer (ESP Web Tools)](https://afer92.github.io/CrownPanelMeteoStation/)**

1. Connect your **CrowPanel 4.2"** via USB-C and click **Installer le firmware (USB)**.
2. Set up your Wi-Fi network directly in the USB dialog (*Improv Serial*) or via the **`CrowPanel Fallback`** hotspot (password: `crowpanel123`, page `http://192.168.4.1`).
3. Add the device to **Home Assistant** (*Settings > Devices & services > ESPHome*) using the default API encryption key:
   ```text
   MDEyMzQ1Njc4OWFiY2RlZjAxMjM0NTY3ODlhYmNkZWY=
   ```
4. Enter your **City Name**, **OpenWeatherMap API Key**, **Latitude**, **Longitude**, and optionally adjust the **Durée de veille** (Sleep Duration) in the device's *Configuration* section.

### 🔋 Battery Mode & Maintenance (Deep Sleep)

The firmware is optimized for battery operation using **Deep Sleep**, while also supporting continuous mains-powered operation:
* **Configurable Automatic Cycle:** By default, the station wakes up every **30 minutes**, fetches weather data, refreshes the e-Paper display, and powers down (`~8–12s` active time). This interval can be adjusted from **5 to 240 minutes** directly in Home Assistant using the **Durée de veille** slider.
* **Manual Wakeup:** Press the **Menu button (`GPIO 2`)** to wake the screen and trigger an immediate weather refresh.
* **Keep Awake for OTA Updates / Mains Operation:**
  1. In **Home Assistant**, go to *Settings > Devices & services > Helpers > + Create Helper > Toggle*.
  2. Name it **`ota_mod_crow`** (entity ID: `input_boolean.ota_mod_crow`).
  3. Turn this toggle **ON** before waking the device (using the **Menu** button): the station will stay awake and online indefinitely, periodically refreshing weather data according to your configured *Durée de veille*. Turn the toggle back **OFF** to put it back to sleep immediately.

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
3. Once added to **Home Assistant**, update your weather settings anytime directly from the device's *Configuration* section without recompiling.

### 6. 🙏 Credits
* Based on the CrowPanel LVGL external component: [ESPBoards/esphome-lvgl-crowpanel-epaper-5.79-4.2](https://github.com/ESPBoards/esphome-lvgl-crowpanel-epaper-5.79-4.2).
* Weather icons by [Material Design Icons](https://pictogrammers.com/library/mdi/).

# Changelog

🇬🇧 **English** | 🇫🇷 **[Français](CHANGELOG.fr.md)**

All notable changes to **CrownPanelMeteoStation** are documented in this file.

---

## [v1.2.10] - 2026-12-10

## v1.2.10

### Français

#### Améliorations
- **Mesure ADC batterie lissée (`samples: 10`)** : ajout de 10 échantillons consécutifs sur `battery_voltage` (`GPIO 8`) pour stabiliser instantanément la lecture dès le réveil sans rallonger le temps d'activité.
- **Documentation matérielle batterie** : ajout du schéma de câblage (`docs/schema_alim.jpg`), du brochage complet du connecteur d'extension `2×10` (20 broches) et des composants recommandés (2× `470 kΩ` `1 %` + condensateur `100 nF`) dans le `README.md`.

#### Corrections
- **Compilation CI** : ajout de `rtc_weather.h` à la racine du dépôt pour résoudre l'échec `esphome.includes` introduit dans `v1.2.9`.
- **Réarmement de la veille (`sleep_after_idle`)** : appel ajouté sur `btn_back` et `btn_confirm` (en plus de `btn_menu`) pour éviter la mise en veille pendant la navigation ou un rafraîchissement manuel.

---

### English

#### Improvements
- **Smoothed battery ADC reading (`samples: 10`)**: added 10-sample burst averaging to `battery_voltage` (`GPIO 8`) for stable readings right on wake without increasing active time.
- **Battery hardware documentation**: added the wiring diagram (`docs/schema_alim.jpg`), full `2×10` (20-pin) expansion header pinout, and recommended parts (2× `470 kΩ` `1%` resistors + `100 nF` decoupling capacitor) to `README.md`.

#### Fixes
- **CI build**: added `rtc_weather.h` at the repository root to fix the `esphome.includes` build failure introduced in `v1.2.9`.
- **Idle sleep reset (`sleep_after_idle`)**: also reset the timer on `btn_back` and `btn_confirm` (in addition to `btn_menu`) so navigation or manual refreshes don't get interrupted.

---

## [v1.2.9] - 2026-12-10

### Français

#### Nouveautés
- **Réveil par bouton (`GPIO2`)** : maintien de l'appareil éveillé avec un délai d'inactivité de **25 s** (`sleep_after_idle`, réarmé à chaque appui) pour laisser le temps de changer de page.
- **Cache météo en mémoire RTC** (`rtc_weather.h`, `RTC_DATA_ATTR`) : sauvegarde de la météo actuelle, des prévisions (`12h`, `4h`, `4j`) et de l'horodatage pour un affichage immédiat dès le réveil, sans usure flash.

#### Corrections
- Restauration du cache RTC et appel à `update_ui` à `priority: -100` (après initialisation des widgets LVGL).
- Visibilité de `lbl_bat_low` et `lbl_cur_precip` pilotée via `lvgl.widget.show` / `lvgl.widget.hide`.
- Glyphes explicites (dont `•`) ajoutés à `font_small` pour les cumuls de précipitations.
- Passage de la requête OpenWeatherMap One Call 3.0 en **HTTPS**.
- Délai avant `deep_sleep.enter` porté à **6 s** pour laisser le rafraîchissement complet de l'e-Paper se terminer.
- Conditions composées (`and:`) corrigées dans `fetch_weather`.

#### Mise à jour
- Placer `rtc_weather.h` dans le même dossier que le YAML ESPHome (chargé via `esphome.includes`).

---

### English

#### What's New
- **Button wake (`GPIO2`)**: keeps the device awake with a **25s** inactivity timeout (`sleep_after_idle`, reset on button presses) so you have time to switch pages.
- **RTC weather cache** (`rtc_weather.h`, `RTC_DATA_ATTR`): stores current conditions, forecasts (`12h`, `4h`, `4d`), and last update time for instant display on wake without flash wear.

#### Fixes
- Restore RTC cache and run `update_ui` at `priority: -100` (after LVGL widgets are created).
- Drive `lbl_bat_low` and `lbl_cur_precip` visibility with `lvgl.widget.show` / `lvgl.widget.hide`.
- Add explicit glyphs (including `•`) to `font_small` for precipitation totals.
- Switch the OpenWeatherMap One Call 3.0 request to **HTTPS**.
- Increase pre-sleep delay to **6s** so full e-Paper refreshes finish cleanly.
- Fix compound `and:` conditions in `fetch_weather`.

#### Upgrade Note
- Place `rtc_weather.h` in the same folder as your ESPHome YAML (loaded via `esphome.includes`).

---

## [v1.2.8] - 2026-12-09

## v1.2.8 — Suivi batterie (HA + e-Paper) / Battery monitoring (HA + e-Paper)

### Français

#### Nouveautés
- **Capteurs batterie dans Home Assistant** : ajout de `Tension batterie` (diagnostic, `GPIO8` avec pont diviseur `×2`) et `Niveau de batterie` (`%`, `device_class: battery`).
- **Jauge graphique sur l'écran** : icône de pile centrée en bas de `lvgl.top_layer`, partagée sur les vues **12h**, **4h** et **4j**.

#### Améliorations
- Mise à jour de la jauge dans `update_ui` même avant validation des données OpenWeatherMap (`weather_valid`).
- Rafraîchissement forcé de la tension et du pourcentage au début de `fetch_weather` (cycle deep sleep 30 min et mode maintenance HA).
- Substitution `bat_adc_pin` configurée sur `GPIO8` et vérifiée sur **CrowPanel 4.2" v1.2** (`4,2 V` ADC / multimètre).

#### Notes de mise à jour
- Conversion actuelle linéaire (`3,30 V` → `0 %`, `4,20 V` → `100 %`).
- Branché en USB-C, la tension reflète la charge et peut afficher une batterie pleine.
- Si l'entité apparaît indisponible pendant le deep sleep sur une installation existante, supprimer puis réajouter l'appareil dans Home Assistant.

---

### English

#### What's New
- **Battery sensors in Home Assistant**: added `Tension batterie` (diagnostic, `GPIO8` with `×2` voltage divider) and `Niveau de batterie` (`%`, `device_class: battery`).
- **On-screen battery gauge**: battery icon centered at the bottom of `lvgl.top_layer`, shared across the **12h**, **4h**, and **4d** views.

#### Improvements
- Updated the gauge in `update_ui` even before OpenWeatherMap data is valid (`weather_valid`).
- Forced voltage and percentage refresh at the start of `fetch_weather` (30-min deep sleep cycle and HA maintenance mode).
- Configured `bat_adc_pin` on `GPIO8` and verified on **CrowPanel 4.2" v1.2** (`4.2 V` ADC / multimeter).

#### Upgrade Notes
- Current percentage mapping is linear (`3.30 V` → `0%`, `4.20 V` → `100%`).
- While plugged into USB-C, the measured voltage reflects charging and may report full.
- If the entity shows as unavailable during deep sleep on an existing setup, remove and re-add the device in Home Assistant.

---

## [v1.2.7] - 2026-12-06

### What's New & Fixes
* **Top bar clock fix:** Moved the header widgets (`lbl_topbar_city` and `lbl_topbar_time`) to the LVGL `top_layer` with explicit coordinates to resolve the alignment issue preventing the time from displaying in the top-right corner.
* **Explicit font glyphs:** Added numbers, the `:` separator, and accented characters to `font_title` to ensure proper rendering.
* **Live minute updates:** Automatically refreshes the UI every minute when deep sleep is disabled (`prevent_deep_sleep` active).

---

## [v1.2.6] - 2026-12-05

This release adds dynamic real-time precipitation intensity (rain and snow) as well as expected precipitation totals across all forecast views.

### ✨ Added
* **Current Precipitation Intensity (`cur_precip`)**: Extracts `rain.1h` and `snow.1h` from OpenWeatherMap One Call 3.0 and conditionally displays the rate below the main weather icon (`x.x mm/h`) only when rain or snow is occurring.
* **Precipitation Totals in Forecasts (`12h`, `4h`, and `4d`)**: Dynamically appends the expected volume next to the precipitation probability (e.g., `80% • 2.4mm` on hourly views and `70% • 4.2mm` on the 4-day view) whenever accumulation reaches `0.1 mm`, automatically adjusting the label font size.
* **Updated Bilingual Previews**: Updated `docs/generate_preview.py` to showcase current rain intensity and forecast totals across the generated screenshots.

> **Upgrade:** Update your `meteopanel.yaml` configuration and flash your CrowPanel 4.2" via OTA or USB.

---

## [v1.2.5] - 2026-12-05

This release adds a graphical wind direction compass to the main header and updates the automated preview generator.

### ✨ Added
* **Graphical Wind Direction Compass (`cur_wind_deg`)**: Fetches the wind angle (`wind_deg`) from OpenWeatherMap One Call 3.0 and renders a dynamic 24×24 px vector compass with an arrow pointing in the wind flow direction using LVGL v9.
* **Updated Preview Generator**: Added the vector compass rendering to `docs/generate_preview.py` for all bilingual preview screenshots (FR/EN) and switched the MDI icon font download to the jsDelivr CDN mirror.

### 🔧 Changed
* **Header Layout Rebalancing (`top_layer`)**: Slightly shifted the right-hand weather metrics (`x: 254` / `x: 280`) to make room for the compass next to the wind speed without overlapping.

> **Upgrade:** Update your `meteopanel.yaml` configuration and flash your CrowPanel 4.2" via OTA or USB.

---

## [v1.2.4] - 2026-12-04

### 🌡️ Enhanced Current Weather Display
* **Feels-Like Temperature**: Displayed right below the main temperature with automatic localization (`Ressenti XX°` / `Feels XX°`).
* **Atmospheric Pressure**: Fetched and displayed in real time (`hPa`) from OpenWeatherMap One Call 3.0.
* **Metric Icons**: Added dedicated 20px Material Design Icons for wind speed, humidity, and atmospheric pressure.

### 🎨 Layout & UI
* **Balanced `top_layer` Layout**: Realigned the main weather icon, temperature, and right-hand metrics column for optimal readability on the 4.2" E-Paper display.

---

## [v1.2.3] - 2026-12-04

### 🌍 Bilingual Support (French / English)
* **Home Assistant Language Selector**: Added a persistent `select` entity (`Langue d'affichage`) to switch seamlessly between French and English.
* **Dynamic Localization**: Automatically updates weekday names (`Dim..Sam` / `Sun..Sat`), the 4-day header suffix (`4j` / `4d`), and footer labels.

### 🎨 UI Fixes & LVGL Optimization
* **Crisp Dividers**: Replaced standard `obj` dividers with native LVGL `line` widgets for sharp 1-bit rendering on E-Paper.
* **Column Alignment**: Fixed Flexbox track centering (`flex_align_track: CENTER`) across all three forecast views (`12h`, `4h`, `4d`).
* **`top_layer` Refactoring**: Shared current weather widgets, dividers, and last update timestamp across all pages to reduce YAML duplication.

---

## [v1.2.2] - 2026-12-04

This release enhances power and deep sleep management by allowing dynamic refresh interval configuration directly from Home Assistant.

### ✨ Key Changes
- **Configurable Sleep Duration (`Durée de veille`):** Added a slider in the Home Assistant device *Configuration* section (adjustable from **5 to 240 minutes** in 5-min steps, persisted in flash memory).
- **Periodic Refresh in Awake / Mains Mode:** When `input_boolean.ota_mod_crow` is turned **ON**, the station stays online and automatically refreshes weather data and the display using the same duration set in the *Durée de veille* slider.
- **Immediate Sleep on Maintenance Exit:** As soon as `input_boolean.ota_mod_crow` is switched from **ON** to **OFF**, the device enters deep sleep within 1 second.
- **Safe Startup API Sync:** Explicitly waits for the Home Assistant API connection (`api.connected`) on wake-up before fetching weather data to ensure the maintenance toggle state is properly read.

### 📊 Detailed Changes vs. v1.2.1

| Feature / Component | v1.2.1 | v1.2.2 |
| :--- | :--- | :--- |
| **Deep Sleep Duration** | Hardcoded to 30 minutes (`sleep_duration: 30min`) | **Dynamic (5–240 min)** via the Home Assistant **"Durée de veille"** entity |
| **Updates While Awake (`ota_mod_crow` = ON)** | No automatic periodic refresh while kept awake | **Periodic weather refresh** matching the *Durée de veille* setting |
| **Exiting Maintenance Mode (`ON` → `OFF`)** | Waited for next weather fetch cycle to sleep | **Immediate deep sleep** (1s after switching to `OFF`) |
| **Wake-up Sequence (`fetch_weather`)** | Waited for Wi-Fi + SNTP time | Waits for **Wi-Fi + SNTP time + Home Assistant API (`api.connected`)** |

---

## [v1.2.1] - 2026-12-03

This release introduces **Deep Sleep** support to enable standalone battery-powered operation, while optimizing e-Paper refresh cycles and Wi-Fi connection times.

### ✨ Key Changes
- **30-Minute Deep Sleep Cycle:** Automatically wakes up every 30 minutes to fetch weather data and update the display, then immediately returns to sleep (35s max runtime failsafe).
- **Hardware Wakeup:** Press the **Menu button (`GPIO 2`)** to wake the station from sleep and trigger an immediate weather update.
- **Home Assistant Maintenance Switch:** Added the **"Maintenir éveillé (OTA)"** switch to prevent sleep during wireless OTA updates or configuration edits.
- **Power Optimizations:** Cuts hardware power to the e-Paper display (`GPIO 7`) and disables Wi-Fi on shutdown, enables `fast_connect: true`, and removes periodic background polling.

### 📊 Detailed Changes vs. v1.2.0

| Feature / Component | v1.2.0 (USB / Mains Powered) | v1.2.1 (Battery / Deep Sleep Mode) |
| :--- | :--- | :--- |
| **Power Management** | Always-on continuous operation | **30-min `deep_sleep` cycle** (~8–12s active wake time, 35s max failsafe) |
| **e-Paper Power (`GPIO 7`)** | Continuously powered | **Powered off (`on_shutdown`)** before entering sleep |
| **Wi-Fi Connection** | Full channel scan on boot | **`fast_connect: true` enabled** + Wi-Fi disabled on shutdown |
| **OWM Weather Fetch** | Periodic polling (every 10 min) | **Single fetch on wake-up** (`on_connect` + SNTP time sync) before sleeping |
| **LVGL UI Rendering** | Periodic loop (`interval: 10s`) | **On-demand `update_ui` script** triggered once after API response |
| **Display Maintenance** | Scheduled 03:00 AM full refresh | **Removed** (every wake-up already performs a clean full refresh) |
| **Menu Button (`GPIO 2`)** | Next page / Long-press full refresh | **Hardware `wakeup_pin`** + page navigation when awake |
| **OTA & HA Configuration** | Always reachable | Controlled via the new **"Maintenir éveillé (OTA)"** switch in Home Assistant |

---

## [v1.2.0] - 2026-11-29

### ✨ Added 4-Day Daily Forecast View (`Day+1` to `Day+4`)
* **New Dedicated View (Page 3):** Alongside the **12h** and **4h** hourly forecast screens, a third page now displays **4-day** daily forecasts (`Day+1` to `Day+4`) showing the day of the week, weather icon, **Max / Min** temperatures, and probability of precipitation.
* **4-Page Navigation:** Use the physical **Menu** (next page) and **Back** (previous page) buttons to cycle through all 4 screens: **12h View** → **4h View** → **4-Day View** → **Full-Screen Clock**.
* **Extended Runtime Configuration:** Changing the city name in **Home Assistant** now dynamically updates the header across all 3 weather dashboards (`City`, `City (4h)`, and `City (4j)`).

### ⚙️ Technical Improvements
* **OpenWeatherMap One Call 3.0 API:** Enabled `daily` forecast data within the existing HTTP request (zero extra API calls) and increased the RX buffer size (`24 KB`) for reliable JSON parsing.

---

## [v1.1.0] - 2026-11-29

### ✨ Added 4-Hour Forecast View
* **Dual Weather Views:** Alongside the main **12h** forecast screen (3-hour steps: `+3h`, `+6h`, `+9h`, `+12h`), a new dedicated page now displays an hour-by-hour **4h** forecast (`+1h`, `+2h`, `+3h`, `+4h`).
* **Navigation:** Use the physical **Menu** (next page) and **Back** (previous page) buttons to cycle through the **12h view**, **4h view**, and **Full-screen Clock**.

### 🐛 Bug Fixes & Improvements
* **Hourly Weather Icons:** Fixed a JSON parsing bug (`weather["id"]`) on the OpenWeatherMap response that caused forecast columns to always display the default cloud icon.
* **LVGL Optimization:** Refactored UI label updates into a cleaner, unified C++ lambda.

---

## [v1.0.1] - 2026-11-28

### What's New
* **No-Recompile Settings:** Added persistent configuration entities (`City Name`, `OpenWeatherMap API Key`, `Latitude`, `Longitude`) accessible directly from the **Home Assistant** UI after initial flashing.
* **Live Updates:** The OpenWeatherMap API request URL and the LVGL top bar city label (`lbl_topbar_left`) now dynamically read from these flash-stored settings.
* **Documentation:** Updated the bilingual `README.md` with Home Assistant runtime customization instructions.

---

## [v1.0.0] - 2026-11-28

### What's New & Features
* **Full LVGL Weather Dashboard:** Displays current temperature, dynamic day/night weather icons, wind speed, and humidity on the 4.2" e-Paper screen (`400×300 px`).
* **12-Hour Hourly Forecast:** 4-column forecast (+3h, +6h, +9h, +12h) showing time, weather icon, temperature, and precipitation probability powered by **OpenWeatherMap One Call API 3.0**.
* **Multi-page UI & Hardware Controls:**
  * Switch between the weather dashboard and a full-screen clock page using the side buttons (`Menu` / `Back`).
  * Trigger an immediate manual weather refresh by pressing the rotary encoder (`Confirm`).
  * Force a full e-Paper refresh (`force_full_update`) via a long press on the `Menu` button, plus an automatic nightly refresh at 03:00 AM.
* **Documentation:** Added a complete bilingual (`FR/EN`) `README.md` covering hardware pinout (ESP32-S3), prerequisites, and `secrets.yaml` setup.

---

[Unreleased]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.10...HEAD
[v1.2.10]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.9...v1.2.10
[v1.2.9]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.8...v1.2.9
[v1.2.8]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.7...v1.2.8
[v1.2.7]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.6...v1.2.7
[v1.2.6]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.5...v1.2.6
[v1.2.5]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.4...v1.2.5
[v1.2.4]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.3...v1.2.4
[v1.2.3]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.2...v1.2.3
[v1.2.2]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.1...v1.2.2
[v1.2.1]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.0...v1.2.1
[v1.2.0]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.1.0...v1.2.0
[v1.1.0]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.0.1...v1.1.0
[v1.0.1]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.0.0...v1.0.1
[v1.0.0]: https://github.com/afer92/CrownPanelMeteoStation/releases/tag/v1.0.0

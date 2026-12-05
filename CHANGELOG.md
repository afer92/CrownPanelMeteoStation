# Changelog

🇬🇧 **English** | 🇫🇷 **[Français](CHANGELOG.fr.md)**

All notable changes to **CrownPanelMeteoStation** are documented in this file.

---

## [Unreleased]

---

## [v1.2.5] - 2026-12-05

### Added
* **Graphical wind direction compass (`cur_wind_deg`)**: Extracted wind angle (`wind_deg`) from OpenWeatherMap and drew a dynamic vector compass (24×24 px) with an arrow pointing in the wind direction using LVGL v9.
* **Compass rendering in previews**: Updated `docs/generate_preview.py` to render the vector compass across all 6 generated screenshots.

### Changed
* **Indicators column alignment (`top_layer`)**: Shifted right-hand icons and values (`x: 254` / `x: 280`) to fit the compass without overlapping the wind speed.

---

## [v1.2.0] - 2026-12-04

### Added
* **Feels-like temperature (`cur_feels_like`)**: Extracted the `feels_like` field from OpenWeatherMap One Call 3.0 and added bilingual display (`Ressenti XX°` / `Feels XX°`) below the main temperature.
* **Atmospheric pressure (`cur_pressure`)**: Fetched and displayed real-time pressure in hectopascals (`hPa`).
* **Dedicated indicator icons (`icon_xs`)**: Loaded Material Design Icons glyphs (20 px) for wind, humidity, and atmospheric pressure.
* **Automated bilingual preview generation**: Updated `docs/generate_preview.py` and added a GitHub Actions workflow to generate all 6 screenshots (`screen_*.jpg` and `screen_en_*.jpg`).

### Changed
* **Top area layout (`top_layer`)**: Rebalanced coordinates for the weather icon, main temperature, and indicators column to fit the feels-like temperature and the third data row without overlap.
* **Documentation (`README.md`)**: Added side-by-side comparison galleries for the French and English versions, and fixed table of contents anchor links.

---

## [v1.1.0] - 2026-12-04

### Added
* **Bilingual language selector (`Français` / `English`)**: Added the `select` entity (`cfg_language`) in Home Assistant with persistent flash storage (`restore_value: true`).
* **Dynamic UI localization**: Automatically translated weekdays (`Dim..Sam` / `Sun..Sat`), header suffix (`4j` / `4d`), and footer captions when switching languages.
* **Shared LVGL styles (`style_definitions`)**: Created reusable `style_sep` and `style_col` styles to unify the appearance of separators and forecast columns.

### Changed
* **UI refactoring via `top_layer`**: Moved current weather (icon, temperature, wind, humidity), separator lines, and last-updated timestamp onto a shared layer across all 3 pages (`12h`, `4h`, and `4d`).
* **Simplified city name updates (`cfg_city_name`)**: The `on_value` event now directly calls `script.execute: update_ui` to preserve the language suffix in the header.
* **Native graphical separators**: Replaced 2-pixel `obj` containers with native LVGL `line` widgets for crisp 1-bit monochrome rendering.

### Fixed
* **Separator line visibility**: Removed default LVGL gray border overrides that made separators invisible on the E-Paper display.
* **Forecast column centering**: Added `flex_align_track: CENTER` and `scrollbar_mode: "OFF"` to each Flexbox container to properly center text and icons.
* **Top black banner**: Removed default rounded corners and borders (`radius: 0`, `border_width: 0`) on the header bar.
* **ESPHome C++ compatibility**: Used `active_index().value_or(0)` instead of `.state` / `.current_option()` to evaluate the active language without compilation errors or pointer comparison issues.

---

## [v1.0.0] - Initial Release

### Added
* **Standalone weather dashboard** for the **Elecrow CrowPanel 4.2" E-Paper (400×300 px)** display running ESPHome and LVGL.
* **Three forecast pages**: `12h` view (3h step), `4h` view (1h step), and `4d` view (D+1 to D+4) powered by the **OpenWeatherMap One Call 3.0** API.
* **Advanced power management (`deep_sleep`)**: Configurable periodic wake-up from Home Assistant (5 to 240 min) and OTA maintenance mode (`input_boolean.ota_mod_crow`).
* **Full hardware navigation**: Support for physical Menu (`GPIO2`), Back (`GPIO1`), wheel click (`GPIO5`), and rotary encoder (`GPIO6` / `GPIO4`) buttons.

[Unreleased]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.5...HEAD
[v1.2.5]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.0...v1.2.5
[v1.2.0]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.1.0...v1.2.0
[v1.1.0]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.0.0...v1.1.0
[v1.0.0]: https://github.com/afer92/CrownPanelMeteoStation/releases/tag/v1.0.0

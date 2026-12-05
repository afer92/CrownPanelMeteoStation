# Journal des modifications (Changelog)

Toutes les modifications notables apportées à **CrownPanelMeteoStation** sont documentées dans ce fichier.

---

## [1.2.5] - 2026-12-05

### Ajouté
* **Boussole graphique de direction du vent (`cur_wind_deg`)** : Extraction de l'angle du vent (`wind_deg`) depuis OpenWeatherMap et dessin d'une boussole vectorielle dynamique (24×24 px) avec flèche orientée vers le sens du vent sous LVGL v9.
* **Rendu de la boussole dans les aperçus** : Mise à jour de `docs/generate_preview.py` pour dessiner la boussole vectorielle sur les 6 captures d'écran générées.

### Modifié
* **Alignement de la colonne d'indicateurs (`top_layer`)** : Décalage des icônes et valeurs de droite (`x: 254` / `x: 280`) pour intégrer la boussole sans chevauchement avec la vitesse du vent.

---

## [1.2.0] - 2026-12-04

### Ajouté
* **Température ressentie (`cur_feels_like`)** : Extraction du champ `feels_like` depuis OpenWeatherMap One Call 3.0 et affichage bilingue (`Ressenti XX°` / `Feels XX°`) sous la température principale.
* **Pression atmosphérique (`cur_pressure`)** : Récupération et affichage en temps réel de la pression en hectopascals (`hPa`).
* **Icônes dédiées aux indicateurs (`icon_xs`)** : Chargement des glyphes Material Design Icons (20 px) pour le vent, l'humidité et la pression atmosphérique.
* **Génération automatique d'aperçus bilingues** : Mise à jour de `docs/generate_preview.py` et ajout d'un workflow GitHub Actions pour produire les 6 captures d'écran (`screen_*.jpg` et `screen_en_*.jpg`).

### Modifié
* **Agencement de la zone supérieure (`top_layer`)** : Rééquilibrage des coordonnées de l'icône météo, de la température principale et de la colonne d'indicateurs pour intégrer la température ressentie et la troisième ligne de données sans chevauchement.
* **Documentation (`README.md`)** : Intégration des galeries comparatives côte à côte pour les versions française et anglaise, et correction des liens d'ancrage du sommaire.

---

## [1.1.0] - 2026-12-04

### Ajouté
* **Sélecteur de langue bilingue (`Français` / `English`)** : Ajout de l'entité `select` (`cfg_language`) dans Home Assistant avec sauvegarde persistante en mémoire flash (`restore_value: true`).
* **Localisation dynamique de l'interface** : Traduction automatique des jours de la semaine (`Dim..Sam` / `Sun..Sat`), du suffixe d'en-tête (`4j` / `4d`) et des légendes du pied de page lors du changement de langue.
* **Styles LVGL partagés (`style_definitions`)** : Création des styles réutilisables `style_sep` et `style_col` pour unifier l'apparence des séparateurs et des colonnes de prévisions.

### Modifié
* **Factorisation de l'interface via `top_layer`** : Déplacement de la météo actuelle (icône, température, vent, humidité), des lignes de séparation et de l'horodatage de mise à jour sur une couche commune aux 3 pages (`12h`, `4h` et `4j`).
* **Mise à jour simplifiée de la ville (`cfg_city_name`)** : L'événement `on_value` appelle désormais directement `script.execute: update_ui` afin de préserver le suffixe de langue dans l'en-tête.
* **Séparateurs graphiques natifs** : Remplacement des conteneurs `obj` de 2 pixels par des widgets `line` natifs LVGL pour un rendu monochrome 1-bit net.

### Corrigé
* **Visibilité des lignes de séparation** : Suppression de l'écrasement par les bordures grises par défaut de LVGL qui rendaient les séparateurs invisibles sur écran E-Paper.
* **Centrage des colonnes de prévisions** : Ajout de `flex_align_track: CENTER` et `scrollbar_mode: "OFF"` sur chaque conteneur Flexbox pour centrer parfaitement les textes et icônes.
* **Bandeau supérieur noir** : Suppression des coins arrondis et bordures par défaut (`radius: 0`, `border_width: 0`) sur la barre d'en-tête.
* **Compatibilité ESPHome C++** : Utilisation de `active_index().value_or(0)` au lieu de `.state` / `.current_option()` pour évaluer la langue active sans erreur de compilation ni problème de comparaison de pointeurs.

---

## [1.0.0] - Version initiale

### Ajouté
* **Tableau de bord météo autonome** pour écran **Elecrow CrowPanel 4.2" E-Paper (400×300 px)** sous ESPHome et LVGL.
* **Trois pages de prévisions** : vue `12h` (pas de 3h), vue `4h` (pas de 1h) et vue `4j` (J+1 à J+4) via l'API **OpenWeatherMap One Call 3.0**.
* **Gestion avancée de l'énergie (`deep_sleep`)** : Réveil périodique configurable depuis Home Assistant (5 à 240 min) et mode maintenance OTA (`input_boolean.ota_mod_crow`).
* **Navigation matérielle complète** : Support des boutons physiques Menu (`GPIO2`), Back (`GPIO1`), confirmation molette (`GPIO5`) et encodeur rotatif (`GPIO6` / `GPIO4`).

[Unreleased]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.5...HEAD
[v1.0.4]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.5...v1.0.4
[v1.0.3]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.0...v1.2.5
[v1.0.2]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.1.0...v1.2.0
[v1.0.1]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.0.0...v1.1.0
[v1.0.0]: https://github.com/afer92/CrownPanelMeteoStation/releases/tag/v1.0.0

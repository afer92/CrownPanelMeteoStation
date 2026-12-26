# Journal des modifications (Changelog)

🇬🇧 **[English](CHANGELOG.md)** | 🇫🇷 **Français**

Toutes les modifications notables apportées à **CrownPanelMeteoStation** sont documentées dans ce fichier.

---

## [Unreleased]

---

## [v1.3.0] - 2026-12-26

### Nouveautés & Améliorations
- **Affichage de la version du firmware (`v1.3.0`)** : ajout de la substitution globale `fw_version` liée aux métadonnées du projet ESPHome (`project.version`) et affichée discrètement dans la barre supérieure noire (`lbl_topbar_version`, alignée à droite juste avant l'horloge).
- **Centralisation de la veille profonde (`try_auto_sleep`)** : factorisation des vérifications de maintien d'éveil (`prevent_deep_sleep` et `woke_by_button`) dans un script unique appelé sur toutes les branches de sortie de `fetch_weather` et `sleep_after_idle`.

### Corrections
- **Synchronisation du rafraîchissement e-Paper (`lvgl` & `update_ui`)** : suppression du déclencheur `on_draw_end: component.update: epd` (qui provoquait des rafraîchissements en rafale pendant la mise à jour des labels) au profit d'un rafraîchissement explicite synchronisé en fin de `update_ui` et lors des changements de page manuels (`btn_menu` / `btn_back`).
- **Exécution en file d'attente de l'interface (`update_ui`)** : passage du script en `mode: queued` afin d'éviter la perte de mises à jour simultanées lors de l'initialisation (`on_boot` / `battery_level`).
- **Réception météo OneCall 3.0 (`fetch_weather`)** : augmentation de `max_response_buffer_size` de `24 576` à `32 768` octets pour garantir l'intégrité des réponses JSON volumineuses.
- **Compatibilité ESPHome / ESP-IDF (`update_ui` & `enter_smart_sleep`)** : correction des appels de polices LVGL (`->get_lv_font()`) et ajustement de la durée de veille critique à `45d` pour éliminer le dépassement de capacité 32 bits (`uint32_t`).

---

## [v1.2.12] - 2026-12-14

### Nouveautés & Améliorations
- **Protection batterie à deux seuils (`enter_smart_sleep` & `on_boot`)** :
  - **Batterie faible (`< 3,60 V`)** : passage automatique de la durée de veille profonde à **6 heures (`360 min`)** pour préserver l'autonomie restante.
  - **Batterie critique (`< 3,50 V`)** : affichage de l'indicateur d'alerte `!` dès le démarrage (`priority: -100`), coupure propre de l'écran e-Paper et du Wi-Fi, puis entrée en **veille profonde illimitée** (minuterie RTC désactivée) jusqu'à un appui sur le bouton **Menu** ou une recharge.
- **Affichage de la date en pied de page (`top_layer`)** : ajout de la date courte localisée (`Lun 14/12` en français, `Mon 12/14` en anglais) entre le pourcentage de batterie et l'heure de dernière mise à jour (`Upd HH:MM`).
- **Documentation mise à jour (`README.md`)** : ajout des seuils de protection batterie (`< 3,60 V` / `< 3,50 V`) et correction du lien Web Flasher dans la section anglaise.

### Corrections
- **Rafraîchissement de l'écran e-Paper (`fetch_weather`)** : ajustement du délai avant mise en veille de `2,5 s` à `4 s` afin de garantir que LVGL et le contrôleur `crowpanel_epaper` terminent toujours le cycle complet de rafraîchissement (`~1,05 s`) avant la coupure d'alimentation (`epd_power`).
- **Workflow GitHub Actions (`ci.yml`)** : nettoyage des caractères `/` dans `GITHUB_REF_NAME` (`VERSION=${VERSION//\//-}`) pour corriger l'échec de copie des binaires (`4/merge`) lors des builds de Pull Requests.

---

## [v1.2.11] - 2026-12-12

### Améliorations
- **Lissage persistant de la batterie en mémoire RTC (`rtc_weather.h`)** : mémorisation de la tension filtrée (`bat_voltage`, `bat_valid`) à travers les cycles de *Deep Sleep* via un filtre monotone décroissant (`-0,02 V` max par cycle) avec détection immédiate de mise en charge (`> +0,08 V`), éliminant totalement les oscillations et rebonds du pourcentage.
- **Veille nocturne prolongée (`120 min`)** : passage automatique de l'intervalle de réveil à **2 heures** entre `00h00` et `06h30` pour maximiser l'autonomie sur batterie LiPo (~20 à 25 jours sur une cellule `3000 mAh`), tout en conservant le réveil instantané via le bouton **Menu**.
- **Réduction du temps d'éveil post-requête** : délai avant entrée en *Deep Sleep* abaissé de `6 s` à `2,5 s` après la mise à jour météo, réduisant de moitié la consommation Wi-Fi active à chaque cycle tout en garantissant le rafraîchissement complet de l'écran e-Paper.
- **Documentation mise à jour (`README.md`)** : ajout des explications sur le filtrage RTC et le planning de veille jour/nuit (en français et en anglais).

### Corrections
- **Mesure ADC au repos (`on_boot`)** : déplacement de la lecture de tension (`samples: 30`) tout au début du démarrage (`priority: 800`), **avant** l'allumage de la dalle e-Paper (`epd_power`) et la connexion Wi-Fi, et passage des capteurs batterie en `update_interval: never` afin d'éviter les chutes de tension liées aux pics radio/écran.

---

## [v1.2.10] - 2026-12-10

### Améliorations
- **Mesure ADC batterie lissée (`samples: 10`)** : ajout de 10 échantillons consécutifs sur `battery_voltage` (`GPIO 8`) pour stabiliser instantanément la lecture dès le réveil sans rallonger le temps d'activité.
- **Documentation matérielle batterie** : ajout du schéma de câblage (`docs/schema_alim.jpg`), du brochage complet du connecteur d'extension `2×10` (20 broches) et des composants recommandés (2× `470 kΩ` `1 %` + condensateur `100 nF`) dans le `README.md`.

### Corrections
- **Compilation CI** : ajout de `rtc_weather.h` à la racine du dépôt pour résoudre l'échec `esphome.includes` introduit dans `v1.2.9`.
- **Réarmement de la veille (`sleep_after_idle`)** : appel ajouté sur `btn_back` et `btn_confirm` (en plus de `btn_menu`) pour éviter la mise en veille pendant la navigation ou un rafraîchissement manuel.

---

## [v1.2.9] - 2026-12-10

### Nouveautés
- **Réveil par bouton (`GPIO2`)** : maintien de l'appareil éveillé avec un délai d'inactivité de **25 s** (`sleep_after_idle`, réarmé à chaque appui) pour laisser le temps de changer de page.
- **Cache météo en mémoire RTC** (`rtc_weather.h`, `RTC_DATA_ATTR`) : sauvegarde de la météo actuelle, des prévisions (`12h`, `4h`, `4j`) et de l'horodatage pour un affichage immédiat dès le réveil, sans usure flash.

### Corrections
- Restauration du cache RTC et appel à `update_ui` à `priority: -100` (après initialisation des widgets LVGL).
- Visibilité de `lbl_bat_low` et `lbl_cur_precip` pilotée via `lvgl.widget.show` / `lvgl.widget.hide`.
- Glyphes explicites (dont `•`) ajoutés à `font_small` pour les cumuls de précipitations.
- Passage de la requête OpenWeatherMap One Call 3.0 en **HTTPS**.
- Délai avant `deep_sleep.enter` porté à **6 s** pour laisser le rafraîchissement complet de l'e-Paper se terminer.
- Conditions composées (`and:`) corrigées dans `fetch_weather`.

### Mise à jour
- Placer `rtc_weather.h` dans le même dossier que le YAML ESPHome (chargé via `esphome.includes`).

---

## [v1.2.8] - 2026-12-09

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

## [v1.2.7] - 2026-12-06

### Nouveautés et corrections
* **Correction de l'heure dans la barre supérieure :** Déplacement de l'en-tête (`lbl_topbar_city` et `lbl_topbar_time`) dans le `top_layer` LVGL avec des coordonnées explicites afin de corriger le problème d'alignement qui masquait l'heure en haut à droite.
* **Intégration complète des glyphes :** Ajout explicite des chiffres, du séparateur `:` et des caractères accentués sur la police `font_title`.
* **Actualisation continue en mode éveillé :** Rafraîchissement automatique de l'affichage chaque minute lorsque le mode veille (*deep sleep*) est désactivé (`prevent_deep_sleep` actif).

---

## [v1.2.6] - 2026-12-05

Cette mise à jour ajoute l'affichage dynamique des précipitations (pluie et neige) en temps réel ainsi que les cumuls prévus sur l'ensemble des vues de prévisions.

### ✨ Ajouté
* **Intensité des précipitations actuelles (`cur_precip`)** : Extraction des champs `rain.1h` et `snow.1h` depuis OpenWeatherMap One Call 3.0 et affichage conditionnel sous l'icône météo principale (`x.x mm/h`) uniquement lorsqu'il pleut ou neige.
* **Cumul de précipitations dans les prévisions (`12h`, `4h` et `4j`)** : Affichage dynamique du volume attendu à côté de la probabilité de pluie (ex. `80% • 2.4mm` en horaire et `70% • 4.2mm` en journalier) dès que le cumul atteint `0.1 mm`, avec adaptation automatique de la taille de police.
* **Aperçus bilingues mis à jour** : Adaptation de `docs/generate_preview.py` pour illustrer l'intensité de pluie actuelle et les cumuls prévus sur les captures d'écran générées.

> **Mise à jour :** Récupérez la dernière version de `meteopanel.yaml` et flashez votre CrowPanel 4.2" via OTA ou USB.

---

## [v1.2.5] - 2026-12-05

Cette mise à jour ajoute l'affichage graphique de la direction du vent sur l'écran principal ainsi que la mise à jour des aperçus automatisés.

### ✨ Ajouté
* **Boussole graphique de direction du vent (`cur_wind_deg`)** : Récupération de l'angle du vent (`wind_deg`) depuis OpenWeatherMap One Call 3.0 et tracé vectoriel d'une boussole dynamique (24×24 px) avec flèche orientée dans le sens du vent sous LVGL v9.
* **Aperçus mis à jour** : Intégration de la boussole vectorielle dans `docs/generate_preview.py` pour l'ensemble des captures d'écran bilingues (FR/EN) et bascule vers le miroir CDN jsDelivr pour la police d'icônes MDI.

### 🔧 Modifié
* **Rééquilibrage de l'en-tête (`top_layer`)** : Décalage léger des indicateurs de droite (`x: 254` / `x: 280`) afin d'intégrer la boussole à côté de la vitesse du vent sans chevauchement.

> **Mise à jour :** Récupérez la dernière version de `meteopanel.yaml` et flashez votre CrowPanel 4.2" via OTA ou USB.

---

## [v1.2.4] - 2026-12-04

### 🌡️ Enrichissement de la météo actuelle
* **Température ressentie** : Affichage dynamique sous la température principale avec traduction automatique (`Ressenti XX°` / `Feels XX°`).
* **Pression atmosphérique** : Récupération et affichage de la pression en temps réel (`hPa`) via OpenWeatherMap One Call 3.0.
* **Icônes dédiées aux indicateurs** : Ajout d'icônes Material Design (20 px) pour le vent, l'humidité et la pression atmosphérique.

### 🎨 Agencement & Interface
* **Rééquilibrage de la zone supérieure (`top_layer`)** : Ajustement des positions de l'icône météo, de la température et de la colonne d'indicateurs pour une lecture claire et aérée sur l'écran E-Paper 4.2".

---

## [v1.2.3] - 2026-12-04

### 🌍 Interface bilingue (Français / Anglais)
* **Sélecteur de langue Home Assistant** : Ajout d'une entité `select` (`Langue d'affichage`) permettant de basculer à la volée entre le français et l'anglais.
* **Traduction dynamique** : Adaptation automatique des jours de la semaine (`Dim..Sam` / `Sun..Sat`), du titre de la vue 4 jours (`4j` / `4d`) et des textes du pied de page.

### 🎨 Corrections graphiques & Optimisation LVGL
* **Séparateurs visibles** : Utilisation des widgets `line` natifs LVGL pour un rendu net en 1-bit.
* **Centrage des colonnes** : Alignement horizontal parfait des prévisions (`flex_align_track: CENTER`) sur les 3 vues (`12h`, `4h`, `4j`).
* **Factorisation `top_layer`** : Mutualisation de l'affichage de la météo actuelle et des séparateurs sur une couche unique partagée entre toutes les pages.

---

## [v1.2.2] - 2026-12-04

Cette mise à jour enrichit la gestion de l'alimentation et du mode veille profonde en permettant de configurer dynamiquement la fréquence de rafraîchissement directement depuis Home Assistant.

### ✨ Changements principaux
- **Durée de veille configurable (`Durée de veille`) :** Ajout d'un curseur dans la section *Configuration* de l'appareil Home Assistant (réglable de **5 à 240 minutes** par pas de 5 min, sauvegardé en mémoire flash).
- **Mise à jour périodique en mode secteur / éveillé :** Lorsque `input_boolean.ota_mod_crow` est activé (**ON**), la station reste connectée et actualise automatiquement la météo et l'écran selon la même durée que celle définie dans le curseur *Durée de veille*.
- **Retour en veille immédiat :** Dès que l'interrupteur `input_boolean.ota_mod_crow` repasse de **ON** à **OFF**, la station entre en veille profonde dans la seconde.
- **Synchronisation API sécurisée au démarrage :** Attente explicite de la connexion à l'API Home Assistant (`api.connected`) avant le lancement de la requête météo pour garantir la lecture de l'état de maintenance dès le réveil.

### 📊 Écarts détaillés par rapport à la v1.2.1

| Fonctionnalité / Composant | Version v1.2.1 | Version v1.2.2 |
| :--- | :--- | :--- |
| **Durée du Deep Sleep** | Fixée en dur à 30 minutes (`sleep_duration: 30min`) | **Dynamique (5 à 240 min)** via l'entité Home Assistant **« Durée de veille »** |
| **Mises à jour en mode éveillé (`ota_mod_crow` = ON)** | Aucune mise à jour automatique en continu | **Actualisation périodique** calée sur le curseur *Durée de veille* |
| **Désactivation du mode maintenance (`ON` → `OFF`)** | Attente d'une nouvelle requête météo avant veille | **Mise en veille immédiate** (1 s après le passage à `OFF`) |
| **Séquence de démarrage (`fetch_weather`)** | Attente Wi-Fi + heure SNTP | Attente **Wi-Fi + heure SNTP + API Home Assistant (`api.connected`)** |

---

## [v1.2.1] - 2026-12-03

Cette mise à jour introduit le mode **Deep Sleep (veille profonde)** afin de rendre la station météo autonome sur batterie, tout en optimisant le cycle de rafraîchissement de l'écran e-Paper et la connexion Wi-Fi.

### ✨ Changements principaux
- **Cycle de veille profonde (30 min) :** Réveil automatique toutes les 30 minutes pour récupérer la météo et mettre à jour l'affichage, suivi d'un retour immédiat en veille (avec sécurité maximale de 35 s).
- **Réveil matériel :** Appui sur le **bouton Menu (`GPIO 2`)** pour sortir la station de sa veille et forcer une actualisation immédiate.
- **Mode maintenance Home Assistant :** Ajout de l'interrupteur **« Maintenir éveillé (OTA) »** pour bloquer la mise en veille lors des mises à jour sans fil ou des modifications de paramètres.
- **Optimisation énergétique :** Coupure matérielle de l'écran (`GPIO 7`) et du Wi-Fi avant la veille, reconnexion rapide (`fast_connect: true`) et suppression des rafraîchissements cycliques inutiles.

### 📊 Écarts détaillés par rapport à la v1.2.0

| Fonctionnalité / Composant | Version v1.2.0 (Alimentation secteur) | Version v1.2.1 (Mode batterie / Deep Sleep) |
| :--- | :--- | :--- |
| **Gestion de l'énergie** | Fonctionnement continu (24h/24) | **Veille profonde (`deep_sleep`)** de 30 min (éveil ~8–12 s, sécurité max 35 s) |
| **Alimentation e-Paper (`GPIO 7`)** | Maintenue active en permanence | **Coupée (`on_shutdown`)** avant chaque entrée en veille pour zéro consommation |
| **Connexion Wi-Fi** | Scan complet des canaux au démarrage | **Mode `fast_connect: true`** activé + désactivation Wi-Fi avant veille |
| **Fréquence météo OWM** | Polling régulier (toutes les 10 min) | **Exécution unique au réveil** (`on_connect` + synchro SNTP) puis mise en veille |
| **Mise à jour interface LVGL** | Boucle périodique (`interval: 10s`) | **Script ponctuel (`update_ui`)** déclenché uniquement après réception des données |
| **Maintenance écran** | Rafraîchissement complet programmé à 03h00 | **Supprimé** (chaque réveil effectue déjà un rafraîchissement complet propre) |
| **Bouton Menu (`GPIO 2`)** | Page suivante / Rafraîchissement forcé | **Réveil matériel (`wakeup_pin`)** + navigation entre les pages |
| **Mises à jour OTA / Config HA** | Accessibles à tout moment | Via le nouvel interrupteur **« Maintenir éveillé (OTA) »** dans Home Assistant |

---

## [v1.2.0] - 2026-11-29

### ✨ Ajout des prévisions journalières sur 4 jours (`J+1` à `J+4`)
* **Nouvelle vue dédiée (Page 3) :** En plus des prévisions horaires sur **12h** et **4h**, une troisième page affiche désormais les tendances météorologiques sur **4 jours** (`J+1`, `J+2`, `J+3`, `J+4`) avec le jour de la semaine, l'icône météo, les températures **Max / Min** et la probabilité de précipitation.
* **Navigation étendue à 4 pages :** Utilisez les boutons physiques **Menu** (page suivante) et **Back** (page précédente) pour faire défiler les 4 écrans : **Vue 12h** → **Vue 4h** → **Vue 4 jours** → **Horloge grand format**.
* **Configuration dynamique étendue :** Le nom de la ville configuré dans **Home Assistant** se met désormais à jour automatiquement sur les 3 écrans météo (`Ville`, `Ville (4h)` et `Ville (4j)`).

### ⚙️ Améliorations techniques
* **API OpenWeatherMap One Call 3.0 :** Activation de la récupération des données `daily` dans la même requête HTTP (aucun appel API supplémentaire) et augmentation de la mémoire tampon de réception (`24 Ko`) pour assurer un parsing JSON fiable.

---

## [v1.1.0] - 2026-11-29

### ✨ Ajout de la vue prévisions sur 4 heures
* **Double vue météo :** En plus de l'écran principal affichant les prévisions sur **12h** (par pas de 3h : `+3h`, `+6h`, `+9h`, `+12h`), une nouvelle page dédiée permet désormais de visualiser les prévisions heure par heure sur **4h** (`+1h`, `+2h`, `+3h`, `+4h`).
* **Navigation :** Utilisez les boutons physiques **Menu** (page suivante) et **Back** (page précédente) pour basculer entre la vue **12h**, la vue **4h** et l'**Horloge grand format**.

### 🐛 Corrections & Améliorations
* **Icônes météo horaires :** Correction d'un bug dans l'analyse de la réponse JSON d'OpenWeatherMap (`weather["id"]`) qui empêchait l'affichage des icônes spécifiques sur les colonnes de prévisions.
* **Optimisation LVGL :** Factorisation de la mise à jour des éléments graphiques pour une exécution plus propre et plus fluide.

---

## [v1.0.1] - 2026-11-28

### Nouveautés
* **Réglages sans recompilation :** Ajout d'entités de configuration persistantes (`Nom de la ville`, `Clé API OpenWeatherMap`, `Latitude`, `Longitude`) directement accessibles depuis l'interface de **Home Assistant** après le premier flashage.
* **Mise à jour en temps réel :** L'URL de requête OpenWeatherMap et le bandeau supérieur LVGL (`lbl_topbar_left`) s'actualisent automatiquement à partir de ces paramètres sauvegardés en mémoire flash.
* **Documentation :** Mise à jour du `README.md` bilingue avec les instructions de personnalisation sous Home Assistant.

---

## [v1.0.0] - 2026-11-28

### Nouveautés & Fonctionnalités
* **Tableau de bord météo complet (LVGL) :** Affichage de la température actuelle, des conditions météo (icônes dynamiques jour/nuit), de la vitesse du vent et du taux d'humidité sur écran e-Paper 4.2" (`400×300 px`).
* **Prévisions horaires sur 12 heures :** Affichage en 4 colonnes (+3h, +6h, +9h, +12h) avec heure, icône météo, température et probabilité de pluie via **OpenWeatherMap One Call API 3.0**.
* **Interface multi-pages & contrôles physiques :**
  * Navigation entre la vue météo et une vue horloge plein écran via les boutons latéraux (`Menu` / `Back`).
  * Actualisation manuelle immédiate des données météo par pression sur l'encodeur rotatif (`Confirm`).
  * Nettoyage complet de l'écran (`force_full_update`) par appui long sur le bouton `Menu` et automatiquement chaque nuit à 03h00.
* **Documentation :** Ajout d'un `README.md` complet et bilingue (FR/EN) détaillant le câblage matériel (ESP32-S3), les prérequis et la configuration `secrets.yaml`.

---

[Unreleased]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.3.0...HEAD
[v1.3.0]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.12...v1.3.0
[v1.2.12]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.11...v1.2.12
[v1.2.11]: https://github.com/afer92/CrownPanelMeteoStation/compare/v1.2.10...v1.2.11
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

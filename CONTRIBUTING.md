# 🤝 Contribuer au projet / Contributing Guide

[🇫🇷 Version Française](#-version-française) | [🇬🇧 English Version](#-english-version)

---

## 🇫🇷 Version Française

Merci de votre intérêt pour **CrownPanelMeteoStation** ! Toutes les contributions (corrections de bugs, améliorations de l'interface LVGL, support d'autres tailles d'écran CrowPanel ou traductions) sont les bienvenues.

### 🐛 Signaler un bug ou suggérer une amélioration
1. Vérifiez d'abord dans l'onglet **Issues** que le problème ou la suggestion n'a pas déjà été signalé.
2. Ouvrez une nouvelle **Issue** en précisant :
   * Le modèle exact de votre carte (ex. `CrowPanel 4.2" v1.2` ou `5.79"`).
   * La version d'**ESPHome** utilisée.
   * Les journaux (*logs*) ESPHome pertinents en cas d'erreur de compilation ou d'exécution.

### 🔧 Proposer une modification (Pull Request)
1. **Forkez** le dépôt sur votre compte GitHub.
2. Créez une branche dédiée à votre modification (`git checkout -b feature/ma-modification` ou `fix/mon-correctif`).
3. **Sécurité (Important) :** Ne validez **jamais** votre fichier `secrets.yaml` ni aucune donnée personnelle (clé API OpenWeatherMap, mot de passe Wi-Fi, coordonnées GPS réelles). Utilisez uniquement des références `!secret`.
4. Testez la compilation de votre fichier YAML avec ESPHome (`esphome compile meteopanel.yaml`) avant de soumettre votre code.
5. Ouvrez une **Pull Request** en décrivant clairement les changements apportés (et en joignant une photo de l'écran si vous avez modifié l'interface graphique LVGL).

---

## 🇬🇧 English Version

Thank you for your interest in **CrownPanelMeteoStation**! All contributions—whether bug fixes, LVGL UI improvements, support for other CrowPanel display sizes, or documentation updates—are welcome.

### 🐛 Reporting Bugs or Suggesting Enhancements
1. Check the **Issues** tab first to make sure the bug or feature request hasn't already been submitted.
2. Open a new **Issue** and include:
   * Your exact hardware revision (e.g., `CrowPanel 4.2" v1.2` or `5.79"`).
   * Your **ESPHome** version.
   * Relevant ESPHome logs if you are experiencing compilation or runtime errors.

### 🔧 Submitting Changes (Pull Request)
1. **Fork** the repository to your GitHub account.
2. Create a dedicated branch for your changes (`git checkout -b feature/my-feature` or `fix/my-fix`).
3. **Security (Important):** **Never** commit your `secrets.yaml` file or any personal credentials (OpenWeatherMap API key, Wi-Fi password, real GPS coordinates). Always use `!secret` placeholders.
4. Validate and compile your YAML configuration using ESPHome (`esphome compile meteopanel.yaml`) before submitting.
5. Open a **Pull Request** with a clear description of your changes (and attach a photo of the display if you modified the LVGL layout).

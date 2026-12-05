import os
import re
import json
import urllib.request

REPO = os.environ["GITHUB_REPOSITORY"]
TOKEN = os.environ["GITHUB_TOKEN"]


def fetch_releases():
    url = f"https://github.com{REPO}/releases?per_page=100"
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return [r for r in data if not r.get("draft")]


def clean_section(text: str) -> str:
    # Supprime les lignes redondantes "Full Changelog:" / "Journal complet des modifications :"
    text = re.sub(
        r"^(?:#{1,4}\s*)?\*{0,2}(?:Full Changelog|Journal complet des modifications)\s*:?\*{0,2}.*$",
        "",
        text,
        flags=re.MULTILINE | re.IGNORECASE,
    )
    # Réduit les sauts de ligne multiples excessifs
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def split_bilingual_body(body: str):
    if not body:
        return "", ""
    # Supprime l'éventuelle barre de langue en tête de release (ex: 🇫🇷 **Français** | 🇬🇧 **English**)
    body = re.sub(r"^.*🇫🇷.*\|.*🇬🇧.*$", "", body, flags=re.MULTILINE).strip()

    fr_match = re.search(
        r"^##\s*🇫🇷[^\n]*\n(.*?)(?=^##\s*🇬🇧|\Z)",
        body,
        flags=re.DOTALL | re.MULTILINE,
    )
    en_match = re.search(
        r"^##\s*🇬🇧[^\n]*\n(.*?)(?=^##\s*🇫🇷|\Z)",
        body,
        flags=re.DOTALL | re.MULTILINE,
    )

    if en_match and fr_match:
        return clean_section(en_match.group(1)), clean_section(fr_match.group(1))
    cleaned = clean_section(body)
    return cleaned, cleaned


def build_changelog(releases, lang: str) -> str:
    if lang == "en":
        lines = [
            "# Changelog",
            "",
            "🇬🇧 **English** | 🇫🇷 **[Français](CHANGELOG.fr.md)**",
            "",
            "All notable changes to **CrownPanelMeteoStation** are documented in this file.",
            "",
            "---",
            "",
        ]
    else:
        lines = [
            "# Journal des modifications (Changelog)",
            "",
            "🇬🇧 **[English](CHANGELOG.md)** | 🇫🇷 **Français**",
            "",
            "Toutes les modifications notables apportées à **CrownPanelMeteoStation** sont documentées dans ce fichier.",
            "",
            "---",
            "",
        ]

    for rel in releases:
        tag = rel["tag_name"]
        pub_date = rel.get("published_at") or rel.get("created_at") or ""
        date_str = pub_date[:10] if pub_date else ""
        en_text, fr_text = split_bilingual_body(rel.get("body", ""))
        content = en_text if lang == "en" else fr_text

        lines.append(f"## [{tag}] - {date_str}")
        lines.append("")
        if content:
            lines.append(content)
            lines.append("")
        lines.append("---")
        lines.append("")

    repo_url = f"https://github.com/{REPO}"
    for i, rel in enumerate(releases):
        tag = rel["tag_name"]
        if i == 0:
            lines.append(f"[Unreleased]: {repo_url}/compare/{tag}...HEAD")
        if i + 1 < len(releases):
            prev_tag = releases[i + 1]["tag_name"]
            lines.append(f"[{tag}]: {repo_url}/compare/{prev_tag}...{tag}")
        else:
            lines.append(f"[{tag}]: {repo_url}/releases/tag/{tag}")

    return "\n".join(lines).strip() + "\n"


def main():
    releases = fetch_releases()
    with open("CHANGELOG.md", "w", encoding="utf-8") as f:
        f.write(build_changelog(releases, "en"))
    with open("CHANGELOG.fr.md", "w", encoding="utf-8") as f:
        f.write(build_changelog(releases, "fr"))


if __name__ == "__main__":
    main()

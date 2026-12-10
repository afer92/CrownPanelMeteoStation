import os
import re
import json
import subprocess

REPO = os.environ["GITHUB_REPOSITORY"]


def fetch_releases():
    output = subprocess.check_output(
        ["gh", "api", f"repos/{REPO}/releases", "--paginate"],
        text=True,
    )
    data = json.loads(output)
    return [r for r in data if not r.get("draft")]


def clean_section(text: str) -> str:
    text = text.replace("\r\n", "\n")
    text = re.sub(
        r"^\s*(?:#{1,4}\s*)?\*{0,2}(?:Full Changelog|Journal complet des modifications)\s*:?\*{0,2}.*$",
        "",
        text,
        flags=re.MULTILINE | re.IGNORECASE,
    )
    # Supprime les séparateurs --- isolés ou répétés en fin de section
    text = re.sub(r"(?:\n\s*---\s*)+$", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def split_bilingual_body(body: str):
    if not body:
        return "", ""
    body = body.replace("\r\n", "\n")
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
            "## [Unreleased]",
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
            "## [Unreleased]",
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

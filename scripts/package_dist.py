#!/usr/bin/env python3
"""Build reproducible plugin archives in dist/ from the repository contents."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
PLUGIN = ROOT / "plugins/nimoteshot"


def add_tree(archive, source, target_prefix):
    for path in sorted(source.rglob("*")):
        if path.is_file():
            archive.write(path, str(Path(target_prefix) / path.relative_to(source)))


def build():
    DIST.mkdir(exist_ok=True)
    with ZipFile(DIST / "nimoteshot-openai-skills-only.zip", "w", ZIP_DEFLATED) as z:
        z.write(PLUGIN / ".claude-plugin/plugin.json", "nimoteshot/.claude-plugin/plugin.json")
        add_tree(z, ROOT / "skills", "nimoteshot/skills")
        z.write(ROOT / "README.md", "nimoteshot/README.md")
        z.write(ROOT / "LICENSE", "nimoteshot/LICENSE")
        for doc in ("PRIVACY.md", "TERMS.md"):
            z.write(ROOT / "docs" / doc, f"nimoteshot/docs/{doc}")
    with ZipFile(DIST / "nimoteshot-openai-mcp-plugin.zip", "w", ZIP_DEFLATED) as z:
        z.write(PLUGIN / "plugin.json", "nimoteshot/plugin.json")
        z.write(PLUGIN / "mcp.json", "nimoteshot/mcp.json")
        add_tree(z, PLUGIN / "skills", "nimoteshot/skills")
        add_tree(z, PLUGIN / "assets", "nimoteshot/assets")
        z.write(ROOT / "README.md", "nimoteshot/README.md")
        z.write(ROOT / "LICENSE", "nimoteshot/LICENSE")
        for doc in ("PRIVACY.md", "TERMS.md"):
            z.write(ROOT / "docs" / doc, f"nimoteshot/docs/{doc}")
    with ZipFile(DIST / "nimoteshot-codex-plugin.zip", "w", ZIP_DEFLATED) as z:
        for name in ("plugin.json", ".mcp.json"):
            z.write(PLUGIN / name, f"nimoteshot/{name}")
        add_tree(z, PLUGIN / ".codex-plugin", "nimoteshot/.codex-plugin")
        add_tree(z, PLUGIN / "skills", "nimoteshot/skills")
        add_tree(z, PLUGIN / "assets", "nimoteshot/assets")
        z.write(ROOT / "README.md", "nimoteshot/README.md")
        z.write(ROOT / "LICENSE", "nimoteshot/LICENSE")
    with ZipFile(DIST / "nimoteshot-claude-plugin.zip", "w", ZIP_DEFLATED) as z:
        z.write(PLUGIN / ".mcp.json", "nimoteshot/.mcp.json")
        add_tree(z, PLUGIN / ".claude-plugin", "nimoteshot/.claude-plugin")
        add_tree(z, PLUGIN / "skills", "nimoteshot/skills")
        add_tree(z, PLUGIN / "assets", "nimoteshot/assets")
        z.write(ROOT / "README.md", "nimoteshot/README.md")
        z.write(ROOT / "LICENSE", "nimoteshot/LICENSE")
        for doc in ("PRIVACY.md", "TERMS.md"):
            z.write(ROOT / "docs" / doc, f"nimoteshot/docs/{doc}")
    for path in sorted(DIST.glob("*.zip")):
        with ZipFile(path) as z:
            names = z.namelist()
            assert z.testzip() is None
        print(f"{path.relative_to(ROOT)}: {len(names)} files, {path.stat().st_size} bytes")


if __name__ == "__main__":
    build()

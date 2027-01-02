from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
errors = []

for markdown in root.rglob("*.md"):
    if ".git" in markdown.parts:
        continue
    text = markdown.read_text(encoding="utf-8")
    for match in re.finditer(r"\[([^\]]*)\]\(([^)]+)\)", text):
        label, target = match.groups()
        if not label.strip():
            errors.append(f"{markdown.relative_to(root)}: empty link label")
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target_path = target.split("#", 1)[0]
        if target_path and not (markdown.parent / target_path).resolve().exists():
            errors.append(f"{markdown.relative_to(root)}: broken local link: {target}")

if not (root / "README.md").is_file():
    errors.append("Missing README.md")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("Markdown documentation check passed")

"""Fails when the version or hash published in this repo drifts from zerotick.app."""
import json
import pathlib
import re
import sys
import urllib.request

root = pathlib.Path(__file__).resolve().parents[2]
repo = json.loads((root / "version.json").read_text(encoding="utf-8-sig"))
request = urllib.request.Request("https://zerotick.app/version.json", headers={"User-Agent": "docs-check"})
with urllib.request.urlopen(request, timeout=30) as response:
    live = json.loads(response.read().decode("utf-8-sig"))

problems = []
for key in ("version", "build", "sha256"):
    if str(repo.get(key)).upper() != str(live.get(key)).upper():
        problems.append(f"version.json {key}: repo {repo.get(key)} != site {live.get(key)}")

for name in ("README.md", "README.tr.md"):
    text = (root / name).read_text(encoding="utf-8-sig")
    hashes = {h.upper() for h in re.findall(r"\b[0-9A-Fa-f]{64}\b", text)}
    if hashes != {repo["sha256"].upper()}:
        problems.append(f"{name}: SHA-256 does not match version.json")
    if not re.search(r"badge/[^)\s]*-" + re.escape(repo["version"]) + "-", text):
        problems.append(f"{name}: version badge is not {repo['version']}")

if not re.search(r"^## " + re.escape(repo["version"]) + r"\b", (root / "CHANGELOG.md").read_text(encoding="utf-8-sig"), re.M):
    problems.append(f"CHANGELOG.md: no entry for {repo['version']}")

for page in list(root.glob("*.md")) + list(root.glob("docs/*.md")):
    for target in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8-sig")):
        path = target.split("#")[0]
        if path and "://" not in path and not path.startswith("mailto:") and not (page.parent / path).exists():
            problems.append(f"{page.name}: broken link {target}")

print("\n".join(problems) or "Docs are consistent.")
sys.exit(1 if problems else 0)

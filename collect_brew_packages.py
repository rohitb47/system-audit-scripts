import json
import subprocess
import sys


def run(command: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, shell=True, text=True, capture_output=True)


brew = run("brew info --json=v2 --installed 2>/dev/null")

if brew.returncode != 0:
    print(json.dumps({"error": brew.stderr.strip() or "brew command failed"}))
    sys.exit(0)

data = json.loads(brew.stdout)
items = []

for formula in data.get("formulae", []):
    desc = (formula.get("desc") or "").strip()
    versions = []

    for installed in formula.get("installed", []):
        version = installed.get("version")
        if version and version not in versions:
            versions.append(version)

    items.append(
        {
            "type": "formula",
            "name": formula.get("name"),
            "version": ", ".join(versions)
            if versions
            else (formula.get("versions", {}).get("stable") or ""),
            "desc": desc,
        }
    )

for cask in data.get("casks", []):
    desc = (cask.get("desc") or "").strip()
    if isinstance(desc, list):
        desc = "; ".join([entry for entry in desc if entry])

    items.append(
        {
            "type": "cask",
            "name": cask.get("token"),
            "version": cask.get("installed") or "",
            "desc": desc,
        }
    )

items.sort(key=lambda item: (item["type"], item["name"] or ""))

print(json.dumps({"count": len(items), "items": items}, indent=2))

import json
import subprocess
import sys


listing = subprocess.run(
    "npm ls -g --depth=0 --json 2>/dev/null",
    shell=True,
    text=True,
    capture_output=True,
)

if listing.returncode not in (0, 1):
    print(json.dumps({"error": listing.stderr.strip() or "npm command failed"}))
    sys.exit(0)

try:
    data = json.loads(listing.stdout or "{}")
except Exception as error:
    print(json.dumps({"error": f"failed to parse npm ls output: {error}"}))
    sys.exit(0)

packages = data.get("dependencies", {}) or {}
items = []

for name, meta in sorted(packages.items()):
    version = meta.get("version", "")
    desc = ""

    view = subprocess.run(
        f"npm view {name} description --json 2>/dev/null",
        shell=True,
        text=True,
        capture_output=True,
    )

    if view.returncode == 0 and view.stdout.strip():
        raw = view.stdout.strip()
        try:
            parsed = json.loads(raw)
            if isinstance(parsed, list):
                desc = "; ".join(str(item) for item in parsed if item)
            else:
                desc = str(parsed)
        except Exception:
            desc = raw.strip('"')

    items.append({"name": name, "version": version, "desc": desc})

print(json.dumps({"count": len(items), "items": items}, indent=2))

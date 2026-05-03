import json
import os
import subprocess


home = os.path.expanduser("~")
entries = [".[!.]*", "..?*", "*"]

command = 'cd "{}" && du -sk {} 2>/dev/null | sort -nr'.format(
    home,
    " ".join(entries),
)

result = subprocess.run(command, shell=True, text=True, capture_output=True)

items = []
for line in result.stdout.splitlines():
    parts = line.split("\t", 1)
    if len(parts) != 2:
        continue

    kilobytes = int(parts[0])
    name = parts[1]

    if name in (".", ".."):
        continue

    items.append(
        {
            "name": name,
            "size_kb": kilobytes,
            "size_gb": round(kilobytes / 1024 / 1024, 2),
            "size_mb": round(kilobytes / 1024, 2),
        }
    )

print(json.dumps({"home": home, "count": len(items), "items": items}, indent=2))

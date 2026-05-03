import json
import os
import subprocess


home = os.path.expanduser("~")
targets = [
    "Library",
    "Documents",
    ".npm",
    "Screen Studio Projects",
    "rohitbajaj.dev",
]

for target in targets:
    path = os.path.join(home, target)

    if not os.path.exists(path):
        continue

    if os.path.isfile(path):
        print(json.dumps({"target": target, "items": []}))
        continue

    command = 'cd "{}" && du -sk .[!.]* ..?* * 2>/dev/null | sort -nr | head -n 25'.format(
        path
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
                "size_gb": round(kilobytes / 1024 / 1024, 2),
                "size_mb": round(kilobytes / 1024, 2),
            }
        )

    print(json.dumps({"target": target, "items": items}))

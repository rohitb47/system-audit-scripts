import json
from pathlib import Path


# This helper mirrors the formatting step used after collecting Homebrew data.
# It expects a file containing the JSON output from collect_brew_packages.py.

source = Path("brew-output.json")
text = source.read_text().split("___BEGIN___COMMAND_DONE_MARKER___")[0].strip()
data = json.loads(text)

formulae = [item for item in data["items"] if item["type"] == "formula"]
casks = [item for item in data["items"] if item["type"] == "cask"]

print(
    json.dumps(
        {
            "formula_count": len(formulae),
            "cask_count": len(casks),
            "total": len(data["items"]),
        },
        indent=2,
    )
)

print("---FORMULAE---")
for item in formulae:
    print(f"{item['name']}|{item['version']}|{item['desc']}")

print("---CASKS---")
for item in casks:
    print(f"{item['name']}|{item['version']}|{item['desc']}")

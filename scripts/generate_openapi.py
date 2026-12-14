import json
from pathlib import Path

from SunCastPy.api.api import app

# /workspace/docs
# /workspace/scripts/generate_openapi.py
output = Path("docs/openapi.json")
# output.parent.mkdir(parents=True, exist_ok=True)

with output.open("w", encoding="utf-8") as file:
    json.dump(app.openapi(), file, indent=2)

print(f"Generated OpenAPI specification: {output}")

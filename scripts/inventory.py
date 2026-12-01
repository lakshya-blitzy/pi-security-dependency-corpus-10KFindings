#!/usr/bin/env python3
from pathlib import Path

root = Path(__file__).resolve().parents[1]
for area in ("dependencies", "security_fixtures"):
    folder = root / area
    print(f"\\n[{area}]")
    for path in sorted(folder.rglob("*")):
        if path.is_file():
            print(f"{path.relative_to(root)}\\t{path.stat().st_size} bytes")

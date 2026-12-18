import argparse
import json
import math
import re
from pathlib import Path

def validate(data):
    if not isinstance(data, dict) or data.get("schema_version") != 1 or data.get("unit") != "mm":
        raise ValueError("Expected schema_version 1 and unit mm")
    parts = data.get("parts")
    if not isinstance(parts, list) or not 1 <= len(parts) <= 1000:
        raise ValueError("Expected 1..1000 parts")
    ids = set()
    for p in parts:
        if not isinstance(p, dict):
            raise ValueError("Invalid part")
        name = p.get("id")
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", name) or name in ids:
            raise ValueError("Invalid or duplicate ID")
        ids.add(name)
        for key in ("origin", "size"):
            v = p.get(key)
            if not isinstance(v, list) or len(v) != 3 or any(type(n) not in (int, float) or abs(n) > 1000000 or not math.isfinite(n) for n in v):
                raise ValueError("Invalid " + key)
            if key == "size" and any(n < 1 for n in v):
                raise ValueError("Minimum size 1 mm")
    return data

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["validate"])
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        data = validate(json.loads(args.file.read_text(encoding="utf-8")))
    except (ValueError, OSError, OverflowError) as exc:
        parser.exit(1, str(exc) + "\n")
    print("Valid:", len(data["parts"]), "parts")

if __name__ == "__main__":
    main()

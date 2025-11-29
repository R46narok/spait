import csv
import json
import sys
from pathlib import Path

def csv_to_json(csv_file, json_file):
    csv_path = Path(csv_file)
    json_path = Path(json_file)

    with open(csv_path, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        data = list(reader)

    with open(json_path, mode="w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print(f"Converted {csv_path} → {json_path}")

if __name__ == "__main__":
    csv_to_json(sys.argv[1], sys.argv[2])

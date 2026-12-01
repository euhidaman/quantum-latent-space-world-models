import argparse
import json
from pathlib import Path
from qiwm_nibi.data import load_dataset


def main():
    parser = argparse.ArgumentParser(description="Validate local development labels without training.")
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    data = load_dataset(args.directory)
    print(json.dumps({"dataset_id": data["manifest"]["dataset_id"], "rows": {
        split: len(data[split]) for split in ("train", "validation")}, "sha256": data["hashes"]}, indent=2))


if __name__ == "__main__":
    main()

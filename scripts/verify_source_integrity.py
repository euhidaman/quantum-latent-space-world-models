"""Verify preserved scientific Python sources against the publication manifest."""
import hashlib
import json
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "docs/source-manifest.json").read_text())
    count = 0
    failures = []
    for entry in manifest["files"]:
        relative = Path(entry["path"])
        if relative.suffix != ".py" or relative.parts[0] == "tests":
            continue
        path = root / relative
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != entry["sha256"]:
            failures.append(str(relative))
        count += 1
    if failures:
        raise SystemExit("Source integrity mismatch: " + ", ".join(failures))
    print(f"Verified {count} preserved Python source files.")


if __name__ == "__main__":
    main()

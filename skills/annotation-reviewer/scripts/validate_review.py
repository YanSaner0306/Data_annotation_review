"""Validate local review-package invariants. No network or browser access."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("package", type=Path)
    args = parser.parse_args()
    package = args.package
    manifest_path = package / "source/task.json"
    if not manifest_path.exists():
        raise SystemExit(f"missing {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    errors: list[str] = []
    if manifest.get("submitted", False):
        errors.append("submitted must remain false")
    if manifest.get("platform_mutation_permitted", False):
        errors.append("platform_mutation_permitted must remain false in a draft")
    approved = package / "review/approved.json"
    if approved.exists():
        data = json.loads(approved.read_text(encoding="utf-8"))
        if data.get("submitted", False):
            errors.append("approved.submitted must remain false")
        for index, item in enumerate(data.get("items", [])):
            if item.get("human_confirmed") and not item.get("evidence"):
                errors.append(f"items[{index}] is confirmed without evidence")
    answer_dir = package / "answer"
    if answer_dir.exists():
        required_answers = (
            "instruction.json", "input.json", "product.json", "rubric-scores.json",
            "rubric-overall.json", "summary.json", "answer-area.md"
        )
        for name in required_answers:
            if not (answer_dir / name).exists():
                errors.append(f"missing answer/{name}")
        for json_name in required_answers[:-1]:
            data = json.loads((answer_dir / json_name).read_text(encoding="utf-8"))
            if data.get("human_confirmed") is True:
                errors.append(f"answer/{json_name} is already human_confirmed")
    for required in ("source/inputs", "source/outputs", "analysis", "review"):
        if not (package / required).exists():
            errors.append(f"missing directory {required}")
    if errors:
        print("INVALID")
        for error in errors:
            print(f"- {error}")
        return 1
    print("VALID: local draft invariants hold; no submission flag detected")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

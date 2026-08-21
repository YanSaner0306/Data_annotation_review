"""Create a local, empty annotation review package. No network or browser access."""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--task-id", required=True)
    parser.add_argument("--subtask-id", required=True)
    parser.add_argument("--role", choices=("A", "B", "C"), default="A")
    parser.add_argument("--project-id", default="7055")
    parser.add_argument("--root", default="reviews")
    args = parser.parse_args()

    package = Path(args.root) / f"{args.subtask_id}-{args.role}"
    for name in ("source/inputs", "source/outputs", "rendered", "analysis", "review"):
        (package / name).mkdir(parents=True, exist_ok=True)

    manifest = {
        "task_id": args.task_id,
        "subtask_id": args.subtask_id,
        "project_id": args.project_id,
        "role": args.role,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "draft",
        "human_confirmed": False,
        "submitted": False,
        "platform_mutation_permitted": False,
        "source_capture_complete": False,
    }
    (package / "source/task.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (package / "review/approved.json").write_text(
        json.dumps({"human_confirmed": False, "submitted": False, "items": []}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(package.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

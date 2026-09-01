# Review package schema

The package root is `reviews/<subtask-id>-<role>/`.

```text
source/task.json
source/task-list.snapshot.txt
source/page-*.snapshot.txt
source/instruction.txt
source/inputs/<index>-<name>
source/outputs/<index>-<name>
source/trajectory.json
source/rubrics.json
rendered/<input-or-output>/<page>.png
analysis/stage-1.json
analysis/stage-2.json
analysis/stage-3.json
analysis/stage-4.json
analysis/rubric-decisions.json
analysis/revised-rubrics.json
analysis/scores.json
review/approved.json
review/form-map.json
```

Finding shape:

```json
{
  "stage": 3,
  "label": "A6",
  "status": "candidate",
  "human_confirmed": false,
  "problem": "中文问题说明",
  "location": "输出文件.pdf，第3页第2段",
  "evidence": "原文或与输入字段的对照",
  "treatment": "保留|新增|删除|修改",
  "confidence": "high|medium|low"
}
```

Approval invariants:

- `human_confirmed` is false for every unreviewed finding, decision, and score.
- `submitted` must be false or absent in local drafts.
- `platform_mutation_permitted` must be false unless the user explicitly authorizes fill mode at action time.
- `source` retains original values; revised values never overwrite them.

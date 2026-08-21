# Complex annotation review rules

This project generates local answer drafts for SkyVendor's complex-domain review task. The browser is read-only: never fill, check, type, save, call write APIs, or submit.

## Review standard

Apply the training PDF's four stages in order:

1. Stage 1: instruction, input files, and evaluation design. Stop downstream judgment only when the task is materially invalid. If the instruction is English and an instruction defect is found, output exactly three fields in this order: `English original`, `中文修改原因`, `English revision`.
2. Stage 2: if the page explicitly says no trajectory address/file, normally emit `无轨迹文件`; when the user explicitly asks to skip missing Trajectory, omit the answer-area block and retain only the local fact.
3. Stage 3: inspect the full output preview/rendering and compare every required deliverable, content, structure, format, professional claim, and input citation. Use labels A1-A8 only with evidence.
4. Stage 4: compare the original Rubrics and any score output with the actual artifact. Preserve the original score mode; score each Rubric using the visible scale.

## Candidate answer contract

Generate `answer/answer-area.md` and JSON files for every answer-area field: instruction labels/explanation, input labels/explanation, trajectory labels/explanation, product labels/explanation, product reason, per-Rubric decision, model score, score reason, instance summary, and quality-control note. All generated values are candidates for human review and must carry `human_confirmed: false`. Do not write them to the website.

## Evidence discipline

Every non-empty finding or score reason names a slide/page/field/Turn/Rubric and quotes or compares visible content. Never infer a status, file property, or visual defect that was not observed. Distinguish a likely defect from a confirmed defect with `confidence`.

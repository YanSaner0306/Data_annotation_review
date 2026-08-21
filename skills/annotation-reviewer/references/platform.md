# SkyVendor capture map

## URLs

- Task list: `https://www.skyvendorise.com/skyvendor/dashboard/annotation/tasks`
- Task workbench: `https://www.skyvendorise.com/corpora/labeling/sdk?subTaskId=<subTaskId>&missionType=label&taskId=<taskId>&projectId=<projectId>`

## Read-only capture order

1. Confirm the task ID, subtask ID, package ID, status, and role in the task list.
2. On the workbench, capture the task id and full Instruction text from `1 指令评估`.
3. In `2 输入文件`, enumerate every displayed file name and size. Open each preview only to read/render it; store a local copy only through an approved download/export path.
4. In `3 Agent执行轨迹`, wait for `Trajectory列表 (N)` to load, capture every Turn in order, and use `Raw JSON` as a read-only inspection view.
5. In `4 产物文件`, enumerate every displayed output, including duplicate names with different sizes. Preview each one fully.
6. In `5 考点评估`, capture every Rubric number, text, weight, scoring mode, existing decision, and reason. Capture overall rubric labels and score-validation fields.
7. In `6 考点修改`, capture the original rule inventory only. Do not edit controls. Record whether each rule has configured score bands.
8. In `7 AI打分`, record whether the action is enabled and whether modified Rubrics exist.
9. In `8 总结`, capture only existing text; do not enter draft text.

## Safety stop

Stop and save the local package if the page shows `保存成功` after any accidental interaction, if a confirmation modal appears, if the task changes status, or if a page control cannot be distinguished between read-only navigation and mutation. Report the page and control; do not retry blindly.

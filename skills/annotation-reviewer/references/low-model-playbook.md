# Low-model execution playbook

Use this when a smaller model has difficulty planning browser actions. Keep the browser turn mechanical: one setup call, one tab, one fixed loop, then stop. Do not ask the model to infer selectors or write any form value.

## One-shot browser capture

After the browser runtime is connected and a logged-in browser handle is available as `edge` or `chrome`, execute this exact shape. The only permitted browser interaction is navigation to the two supplied URLs and clicking visible tab navigation.

```js
var b = globalThis.chrome ?? globalThis.edge;
var t = await b.tabs.new();
await t.goto("https://www.skyvendorise.com/corpora/labeling/sdk?subTaskId=65387927&missionType=label&taskId=46125&projectId=7055");
await t.playwright.waitForTimeout(1200);
var fs = await import("node:fs/promises");
var root = "D:/实习/数据标注评审/reviews/65387927-A/source/";
var first = await t.playwright.domSnapshot();
await fs.writeFile(root + "page-1-instruction.snapshot.txt", first, "utf8");
var jobs = [
  ["2 输入文件", "page-2-input.snapshot.txt", 800],
  ["3 Agent执行轨迹", "page-3-trajectory.snapshot.txt", 2500],
  ["4 产物文件", "page-4-outputs.snapshot.txt", 800],
  ["5 考点评估", "page-5-rubrics.snapshot.txt", 800],
  ["6 考点修改", "page-6-rubric-edit.snapshot.txt", 800],
  ["7 AI打分", "page-7-ai-score.snapshot.txt", 500],
  ["8 总结", "page-8-summary.snapshot.txt", 500]
];
for (var [label, file, wait] of jobs) {
  await t.playwright.getByRole("tab", {name: label}).click();
  await t.playwright.waitForTimeout(wait);
  await fs.writeFile(root + file, await t.playwright.domSnapshot(), "utf8");
}
```

If a tab click fails, stop and report the label. Do not try coordinates, guessed selectors, reloads, or form controls. Run the local parser instead:

```powershell
python skills\annotation-reviewer\scripts\build_candidate.py reviews\65387927-A
python skills\annotation-reviewer\scripts\validate_review.py reviews\65387927-A
```

The parser produces observable facts and review TODOs; it intentionally does not decide professional labels or scores.

## Recovery rules

- Browser unavailable: do not substitute HTTP requests or inspect cookies. Ask the user to reconnect the browser extension.
- Login page: stop; ask the user to sign in, then rerun the fixed capture loop.
- `保存成功` visible: this is a page fact, not permission to write. Continue only with tab navigation.
- Missing snapshot: rerun only the named tab after confirming it is visible. Never repeat all tabs blindly.
- Preview dialog or iframe: record its existence and URL metadata only; do not click editor controls inside the preview.

**使用方法**

在项目根目录运行：

```
python skills\annotation-reviewer\scripts\init_review.py `
  --task-id 46125 `
  --subtask-id 65387927 `
  --role A
```

如果你是 B：

```
python skills\annotation-reviewer\scripts\init_review.py `
  --task-id 46125 `
  --subtask-id 65387927 `
  --role B
```

然后在 Codex 中显式调用：

```
$annotation-reviewer
```

或直接说明：

```
读取 D:\实习\数据标注评审\skills\annotation-reviewer\SKILL.md，
对 SkyVendor 任务 46125 / 子任务 65387927 执行只读采集和本地评审，
不要填写网页，不要保存，不要提交。
```

Skill 的工作顺序是：

1. Chrome 只读读取任务页面。
2. 将指令、输入文件、Trajectory、全部产物和 Rubrics 保存到 `reviews/<subtask>-<role>/source`。
3. 本地执行 Stage 1 到 Stage 4 分析。
4. 生成带证据位置的候选标签、Rubric 处理建议和评分草稿。
5. 你在本地审核包中确认和修改。
6. 未经你单独授权，不向网页输入任何内容。
7. 即使授权回填，也只回填已确认内容，最终“提交任务”仍由你手动点击。

验证审核包：

```
python skills\annotation-reviewer\scripts\validate_review.py `
  reviews\65387927-A
```

成功时会显示：

```
VALID: local draft invariants hold; no submission flag detected
```

当前没有采集或填写任何标注结果，平台任务仍保持原状态。
低性能模型现在可以使用固定顺序，不需要自行规划浏览器：

```text
连接浏览器
→ 打开任务页
→ 按 2、3、4、5、6、7、8 顺序点击页签
→ 保存 DOM 快照
→ 运行本地候选分析
→ 输出本地审核摘要
```

运行命令：

```powershell
cd "D:\实习\数据标注评审"

python skills\annotation-reviewer\scripts\init_review.py `
  --task-id 46125 `
  --subtask-id 65387927 `
  --role A

python skills\annotation-reviewer\scripts\build_candidate.py `
  reviews\65387927-A

python skills\annotation-reviewer\scripts\validate_review.py `
  reviews\65387927-A
```

验证结果：

```text
Skill is valid!
VALID: local draft invariants hold; no submission flag detected
```

低版本模型应显式调用：

```text
$annotation-reviewer
```

并附加：

```text
使用 low-model-playbook.md 的固定采集流程。
只读采集，不填写网页，不保存，不提交。
```

目前自动化已经能稳定完成“页面采集 + 本地事实提取 + 候选评审包生成”。真正的专业判断、Rubric 增删改和最终评分仍保留给你人工确认，符合培训文档要求。

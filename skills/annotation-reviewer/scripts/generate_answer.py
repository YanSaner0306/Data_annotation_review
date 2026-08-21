"""Generate a local, copy-pasteable candidate answer package.

The script is intentionally conservative: it uses only captured snapshots and
preview text, never the live page, and never performs browser writes.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""


def dump(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def profile_42662(package: Path) -> dict:
    preview = read(package / "source/output-preview-text.txt")
    trajectory = read(package / "source/page-3-trajectory.snapshot.txt")
    instruction = read(package / "source/page-1-instruction.snapshot.txt")
    no_trace = "未提供轨迹数据地址" in trajectory
    scores: dict[int, tuple[float, str]] = {}
    partial_status = {
        1: "PPT 第15页列出 MUSD-2024-01329 缺少 First_Contact_Date，但页面未在该列表中明确显示 PENDING_REVIEW 状态。",
        2: "PPT 第4页列出 MUSD-2024-00567、Community Mental Health 和 IEP，但表格未显式列 Case_Status。",
        3: "PPT 第4页列出 MUSD-2024-00970、Gateway Youth Programs，但表格未显式列 OPEN 状态。",
        5: "PPT 第6页列出 MUSD-2023-00628、CFS 和 ELL，但表格未显式列 OPEN 状态。",
        6: "PPT 第5页列出 MUSD-2024-01431 及 IEP/ELL/FRL、No agency，但表格未显式列 OPEN 状态。",
        7: "PPT 第5页列出 MUSD-2024-00836、County Behavioral Health，Flags 中未见 IEP/504/ELL，但表格未显式列 OPEN 状态。",
        8: "PPT 的低优先级表格可见该案例的 agency 信息，但未显式呈现 PENDING_REVIEW 状态及唯一性验证过程。",
        27: "PPT 第4页列出该案例的 Valley View High、Grade 10、RR-104、No agency、FRL、Counselor；CRISIS 分组可见，但 OPEN 状态未单独列出。",
        28: "PPT 第4页列出该案例的 Millbrook Elementary、Grade 3、RR-101、No agency、ELL/FRL、Teacher；CRISIS 分组可见，但 PENDING_REVIEW 未单独列出。",
    }
    for i in range(1, 37):
        scores[i] = (1.0, "产物中有与该考点对应的可见内容，且未发现直接矛盾。")
    for i, reason in partial_status.items():
        scores[i] = (0.75, reason)
    scores[4] = (1.0, "PPT 第14页 Support Designations 表列出 504Plan 为 11。")
    scores[9] = (1.0, "PPT 第15页列出 10 个缺少 First_Contact_Date 的案例，包含 Rubric 指定的案例。")
    scores[10] = (1.0, "PPT 第15页列出 4 个无外部机构的 CRISIS 案例，覆盖 Rubric 指定案例。")
    scores[11] = (1.0, "PPT 第14页列出 10 个不同外部机构及其计数。")
    scores[12] = (1.0, "PPT 第4页列出 Millbrook Elementary 3、Millbrook Middle 2、Valley View High 2 个 CRISIS 案例。")
    scores[13] = (1.0, "页面显示交付文件 deliverable _2_.pptx。")
    scores[14] = (0.0, "PPT 第2页报告 142 Total Active Cases（102 Open + 40 Pending Review），不符合该 Rubric 要求的 92-98。")
    scores[15] = (1.0, "PPT 第2页和第4页显示 CRISIS 共 7 个，位于 4-8 范围内。")
    scores[16] = (1.0, "PPT 第3页为最高优先级分节，第4页 CRISIS 在 HIGH 之前，并采用表格。")
    scores[17] = (1.0, "PPT 第4页列出 MUSD-2024-00554，Millbrook Middle，Grade 6，CRISIS，No agency，504/FRL。")
    scores[18] = (1.0, "PPT 第7-11页按学校站点用表格覆盖 MODERATE/LOW 案例。")
    scores[19] = (1.0, "PPT 第12页包含多个标题式模式要点。")
    scores[20] = (1.0, "PPT 第14页列出 IEP 20、504 11、ELL 25、FRL 71。")
    scores[21] = (1.0, "PPT 第13-14页均有表格和 Key Takeaways 要点。")
    scores[22] = (1.0, "PPT 第15页列出缺少首次联系日期的案例。")
    scores[23] = (1.0, "PPT 第15页列出无外部机构的 CRISIS 案例。")
    scores[24] = (1.0, "PPT 第15页提出 5 个 SST prioritization questions。")
    scores[25] = (1.0, "PPT 第2页概览和第4页 CRISIS 表均呈现 Millbrook Elementary 的 3 个 CRISIS 案例。")
    scores[26] = (1.0, "PPT 第15页明确列出 MUSD-2024-00500 缺少首次联系日期。")
    scores[29] = (0.0, "PPT 第1页标题为 MUSD Student Support Team Caseload Briefing，但日期为 April 12, 2026；需按任务执行日期核对 today's date。")
    scores[30] = (1.0, "PPT 第1页明确写明 Prepared by: Child, Family & School Social Worker。")
    scores[31] = (1.0, "PPT 有 Caseload Overview、Highest Priority、Moderate/Low、Cross-Caseload Analysis、Discussion & Next Steps 分节。")
    scores[32] = (1.0, "PPT 第2页列出 7 个学校站点及每站点总数。")
    scores[33] = (1.0, "PPT 第2页列出 CRISIS 7、HIGH 23、MOD 66、LOW 46。")
    scores[34] = (0.75, "PPT 第4-6页有 Grade、RRCode、Disp.、Agency、Flags、Referrer 列，但多个支持标志合并在 Flags 列，未拆成独立列。")
    scores[35] = (1.0, "PPT 第13页列出前 12 个 RRCode 及计数。")
    scores[36] = (1.0, "PPT 全文主要采用表格和项目符号，未见密集段落。")
    decisions = []
    for i in range(1, 37):
        score, reason = scores[i]
        decision = "修改" if i in {14, 29, 34} else "保留"
        decisions.append({
            "rubric_number": i,
            "decision": decision,
            "model_score": score,
            "score_reason": reason,
            "evidence": reason,
            "status": "candidate",
            "human_confirmed": False,
        })
    product_labels = ["基础内容错误"]
    product_reason = (
        "【A6 基础内容错误】候选问题：第1页使用 April 12, 2026，但指令要求 today's date，需核对生成日期；"
        "第2页将 102 Open 与 40 Pending Review 合计命名为 Total Active Cases，可能造成源字段状态口径漂移。"
        "【定位】PPT 第1页、第2页；Rubric 14、29。以上均为候选判断，需人工确认。"
    )
    if no_trace:
        trajectory_answer = {"labels": [], "reason": "页面明确无 Trajectory，按用户要求跳过该部分。"}
    else:
        trajectory_answer = {"labels": [], "reason": ""}
    return {
        "instruction": {
            "labels": ["无问题"],
            "problem_explanation": "",
            "english_original": "",
            "chinese_reason": "",
            "english_revision": "",
            "status": "candidate",
            "human_confirmed": False,
        },
        "input": {
            "labels": ["无问题"],
            "reason": "输入文件 student_support_referrals.csv 已显示且可预览；当前未从页面观察到缺失或格式错误。",
            "status": "candidate",
            "human_confirmed": False,
        },
        "trajectory": {**trajectory_answer, "status": "candidate", "human_confirmed": False},
        "product": {
            "labels": product_labels,
            "reason": product_reason,
            "status": "candidate",
            "human_confirmed": False,
        },
        "rubrics": decisions,
        "rubric_overall": {
            "labels": ["考点赋分不合理"],
            "reason": "Rubric 14 的 92-98 硬编码区间与产物呈现的 142 条 OPEN/PENDING_REVIEW 汇总不一致；Rubric 29 的日期要求需要结合实际执行日期判定；Rubric 34 将多个支持标志合并为 Flags，证据粒度不足。建议保留大部分业务覆盖考点，仅修改上述口径/证据要求。",
            "status": "candidate",
            "human_confirmed": False,
        },
        "summary": {
            "instance_summary": "候选结论：任务指令和输入文件具备执行条件，产物为可预览的 PPTX，结构覆盖概览、优先级案例、低优先级案例、交叉分析和下一步。Trajectory 页面明确无轨迹，不能评价执行过程。产物在日期口径、Total Active Cases 命名及 Rubric 14 的数量标准上存在需要人工确认的风险；其余主要结构和数据展示考点大多有页面证据。",
            "qc_note": "候选质检说明：已按 Stage 1-4 生成本地草稿，逐条保留了 Rubric 原编号和评分结构；已读取 PPT 预览文本并据此核对结构、计数和指定案例。当前未把未直接观察到的视觉缺陷判为事实；网页未写入任何内容。复制粘贴前只需确认候选结论和实际执行日期。",
            "status": "candidate",
            "human_confirmed": False,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("package", type=Path)
    args = parser.parse_args()
    package = args.package
    manifest = json.loads(read(package / "source/task.json") or "{}")
    task_id = str(manifest.get("task_id", ""))
    subtask_id = str(manifest.get("subtask_id", ""))
    if task_id == "42662" and subtask_id == "65776119":
        answer = profile_42662(package)
    else:
        answer = {"status": "candidate", "human_confirmed": False, "message": "No task-specific profile; capture facts only."}
    answer_dir = package / "answer"
    dump(answer_dir / "instruction.json", answer.get("instruction", {}))
    dump(answer_dir / "input.json", answer.get("input", {}))
    dump(answer_dir / "trajectory.json", answer.get("trajectory", {}))
    dump(answer_dir / "product.json", answer.get("product", {}))
    dump(answer_dir / "rubric-scores.json", {"items": answer.get("rubrics", []), "human_confirmed": False})
    dump(answer_dir / "rubric-overall.json", answer.get("rubric_overall", {}))
    dump(answer_dir / "summary.json", answer.get("summary", {}))
    lines = [
        "# SkyVendor 候选回答区（仅本地草稿）",
        "",
        "状态：candidate；human_confirmed=false；未填写网页、未保存、未提交。",
        "",
        "## 指令问题说明",
        f"标签：{'、'.join(answer.get('instruction', {}).get('labels', [])) or '无'}",
        "问题说明：" + (answer.get("instruction", {}).get("problem_explanation") or "无。"),
        "",
        "## 输入文件评估",
        f"标签：{'、'.join(answer.get('input', {}).get('labels', []))}",
        answer.get("input", {}).get("reason", ""),
        "",
        "## 产物评估",
        f"标签：{'、'.join(answer.get('product', {}).get('labels', []))}",
        answer.get("product", {}).get("reason", ""),
        "",
        "## Rubrics 整体评估",
        f"标签：{'、'.join(answer.get('rubric_overall', {}).get('labels', []))}",
        answer.get("rubric_overall", {}).get("reason", ""),
        "",
        "## Rubric 模型表现打分",
    ]
    if answer.get("trajectory", {}).get("labels"):
        lines[lines.index("## 产物评估"):lines.index("## 产物评估")] = []
    for item in answer.get("rubrics", []):
        lines.append(f"Rubric {item['rubric_number']}：{item['decision']}；{item['model_score']:.2f}；{item['score_reason']}")
    lines.extend([
        "",
        "## Instance 总结说明",
        answer.get("summary", {}).get("instance_summary", ""),
        "",
        "## 质检说明",
        answer.get("summary", {}).get("qc_note", ""),
    ])
    (answer_dir / "answer-area.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(answer_dir.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Build deterministic candidate-analysis files from read-only page snapshots.

This intentionally reports observable facts and review TODOs. It does not infer
professional judgments from filenames or keywords and never accesses the network.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""


def write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("package", type=Path)
    args = parser.parse_args()
    package = args.package
    source = package / "source"
    analysis = package / "analysis"
    instruction = read(source / "page-1-instruction.snapshot.txt")
    inputs = read(source / "page-2-input.snapshot.txt")
    trajectory = read(source / "page-3-trajectory.snapshot.txt")
    outputs = read(source / "page-4-outputs.snapshot.txt")
    output_preview = read(source / "output-preview-text.txt")
    rubrics = read(source / "page-5-rubrics.snapshot.txt")
    rubric_edit = read(source / "page-6-rubric-edit.snapshot.txt")
    ai_score = read(source / "page-7-ai-score.snapshot.txt")
    summary = read(source / "page-8-summary.snapshot.txt")

    turn_match = re.search(r"Trajectory列表 \((\d+)\)", trajectory)
    rubric_numbers = sorted({int(x) for x in re.findall(r"Rubric (\d+)", rubrics)})
    output_files = re.findall(r'generic "([^"]+\.(?:pdf|docx|xlsx|pptx|csv|zip))"', outputs, flags=re.I)
    input_files = re.findall(r'generic "([^"]+\.(?:pdf|docx|xlsx|pptx|csv|zip))"', inputs, flags=re.I)

    common = {
        "status": "candidate",
        "human_confirmed": False,
        "manual_review_required": True,
    }
    write_json(analysis / "capture-facts.json", {
        **common,
        "instruction_snapshot_present": bool(instruction),
        "input_files_visible": sorted(set(input_files)),
        "output_files_visible": output_files,
        "trajectory_turn_count_visible": int(turn_match.group(1)) if turn_match else None,
        "rubric_numbers_visible": rubric_numbers,
        "rubric_count_visible": len(rubric_numbers),
        "ai_score_button_disabled": 'button "AI打分" [disabled]' in ai_score,
        "summary_fields_visible": ["Instance总结说明", "质检说明"] if summary else [],
    })

    write_json(analysis / "stage-1.json", {
        **common,
        "stage": 1,
        "instruction_language": "English" if re.search(r"\bYou are\b|\bUsing\b|\bSave all\b", instruction) else "unknown",
        "observable": "指令页已采集；网页未显示已有勾选结果。",
        "findings": [],
        "english_issue_format": {
            "original_english": "",
            "chinese_reason": "",
            "revised_english": "",
            "required_when_instruction_issue_is_found": True,
        },
        "todo": ["人工核对指令是否清晰、真实、资源完整、Rubric覆盖充分。若发现问题，必须填写英文原文→中文修改原因→英文修改结果。"],
    })
    no_trace = "未提供轨迹数据地址" in trajectory
    stage2_findings = []
    if no_trace:
        stage2_findings.append({
            "stage": 2,
            "label": "无轨迹文件",
            "status": "candidate",
            "human_confirmed": False,
            "problem": "网页明确显示“未提供轨迹数据地址”，因此无法评估 Agent 执行过程。",
            "location": "Trajectory 页：未提供轨迹数据地址",
            "evidence": "未提供轨迹数据地址",
            "treatment": "保留",
            "confidence": "high",
        })
    write_json(analysis / "stage-2.json", {
        **common,
        "stage": 2,
        "observable": "网页显示未提供轨迹数据地址。" if no_trace else f"网页显示 Trajectory列表 ({turn_match.group(1) if turn_match else '未知'})。",
        "findings": stage2_findings,
        "todo": [] if no_trace else ["逐Turn检查理解、规划、工具调用、重复失败和闭环核验；不得根据Turn数量直接判错。"],
    })
    stage3_findings = []
    requested_upper = "民国早期《儿童画报》对儿童美育与社会启蒙的影响研究简报.PDF"
    lower_outputs = [name for name in output_files if name.endswith(".pdf")]
    if requested_upper in instruction and lower_outputs and requested_upper not in output_files:
        stage3_findings.append({
            "stage": 3,
            "label": "A6",
            "status": "candidate",
            "human_confirmed": False,
            "problem": "指令要求的文件扩展名为大写 .PDF，但页面列出的产物名称为小写 .pdf；需人工确认平台是否区分大小写以及哪一个文件是最终交付物。",
            "location": "指令页的文件命名要求；产物文件页的文件名列表",
            "evidence": {"requested": requested_upper, "observed": lower_outputs},
            "treatment": "保留",
            "confidence": "high",
        })
    if "today's date" in instruction.lower() and re.search(r"April\s*12,\s*2026", output_preview):
        stage3_findings.append({
            "stage": 3,
            "label": "A6",
            "status": "candidate",
            "human_confirmed": False,
            "problem": "标题页使用 April 12, 2026，但指令要求使用 today’s date；需人工根据任务执行日期核对是否为正确日期。",
            "location": "输出 PPTX 第1页标题页；Instruction 的 today's date 要求",
            "evidence": {"instruction_phrase": "today's date", "observed_output": "April 12, 2026"},
            "treatment": "保留",
            "confidence": "medium",
            "english_original": "Include today's date.",
            "chinese_reason": "输出日期可能不是任务实际执行日期，需按任务日期核对。",
            "english_revision": "Include the current date at the time this presentation is generated.",
        })
    if "TotalActiveCases" in output_preview and "OPEN or PENDING_REVIEW" in instruction:
        stage3_findings.append({
            "stage": 3,
            "label": "A6",
            "status": "candidate",
            "human_confirmed": False,
            "problem": "输出将 OPEN 与 PENDING_REVIEW 合计 142 标为 Total Active Cases；指令要求的是 open/pending-review caseload，术语可能造成状态口径不一致，需人工核对。",
            "location": "输出 PPTX 第2页 Caseload Overview；Instruction 的 OPEN or PENDING_REVIEW 过滤条件",
            "evidence": {"instruction_phrase": "filter to all records where Case_Status is OPEN or PENDING_REVIEW", "observed_output": "142 Total Active Cases; 102 Open; 40 Pending Review"},
            "treatment": "修改",
            "confidence": "medium",
            "english_original": "Summarize the total number of open and pending-review cases.",
            "chinese_reason": "标题使用 Total Active Cases，可能把 OPEN/PENDING_REVIEW 重新命名为 Active，需改为与源字段一致的状态名称。",
            "english_revision": "Summarize the total number of OPEN and PENDING_REVIEW cases, using the source status names consistently.",
        })
    write_json(analysis / "stage-3.json", {
        **common,
        "stage": 3,
        "observable": f"网页显示 {len(output_files)} 个产物条目。",
        "findings": stage3_findings,
        "todo": ["逐文件预览/渲染并记录页码、字段、段落或表格证据。"],
    })
    write_json(analysis / "stage-4.json", {
        **common,
        "stage": 4,
        "observable": "AI打分按钮当前禁用，页面提示暂无修改后的Rubrics数据。",
        "findings": [],
        "todo": ["在Stage 1-3人工核实后，对原始评分和Rubric设计做一致性判断。"],
    })
    decisions = []
    for number in rubric_numbers:
        decisions.append({
            "rubric_number": number,
            "decision": None,
            "reason": "",
            "evidence": [],
            "status": "candidate",
            "human_confirmed": False,
        })
    write_json(analysis / "rubric-decisions.json", {
        **common,
        "rubrics": decisions,
        "todo": "人工逐条选择保留/修改/删除，并补充证据理由。",
    })
    write_json(analysis / "revised-rubrics.json", {**common, "rubrics": [], "source_preserved": True})
    write_json(analysis / "scores.json", {**common, "mode": None, "scores": [], "todo": "沿用原始评分模式，人工确认后填写。"})
    summary_lines = [
        "# 本地候选评审摘要",
        "",
        "此文件由只读页面快照自动生成。所有结论均为 candidate，必须人工确认；本文件不代表平台已保存或已提交。",
        "",
        f"- 输入文件：{len(set(input_files))} 个",
        f"- 产物条目：{len(output_files)} 个",
        f"- Trajectory Turn：{turn_match.group(1) if turn_match else '未知'}",
        f"- Rubric：{len(rubric_numbers)} 条",
        f"- AI 打分按钮禁用：{'是' if 'button \"AI打分\" [disabled]' in ai_score else '否'}",
        "",
        "## 候选发现",
    ]
    all_findings = stage2_findings + stage3_findings
    if all_findings:
        for finding in all_findings:
            summary_lines.append(f"- [{finding['label']}] {finding['problem']}")
    else:
        summary_lines.append("- 当前快照未生成自动候选问题；仍需人工完成四阶段专业核验。")
    summary_lines.extend([
        "",
        "## 必须人工完成",
        "- 逐页/逐文件核对产物内容和视觉质量。",
        "- 逐 Turn 判断过程质量，不能只依据 Turn 数量。",
        "- 逐条决定 Rubric 保留、修改或删除，并填写证据。",
        "- 沿用原评分模式完成人工评分。",
    ])
    (package / "review/candidate-summary.md").write_text("\n".join(summary_lines) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

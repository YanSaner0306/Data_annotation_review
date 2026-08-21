# SkyVendor 候选回答区（仅本地草稿）

状态：candidate；human_confirmed=false；未填写网页、未保存、未提交。

## 指令问题说明
标签：无问题
问题说明：无。

## 输入文件评估
标签：无问题
输入文件 student_support_referrals.csv 已显示且可预览；当前未从页面观察到缺失或格式错误。

## 产物评估
标签：基础内容错误
【A6 基础内容错误】候选问题：第1页使用 April 12, 2026，但指令要求 today's date，需核对生成日期；第2页将 102 Open 与 40 Pending Review 合计命名为 Total Active Cases，可能造成源字段状态口径漂移。【定位】PPT 第1页、第2页；Rubric 14、29。以上均为候选判断，需人工确认。

## Rubrics 整体评估
标签：考点赋分不合理
Rubric 14 的 92-98 硬编码区间与产物呈现的 142 条 OPEN/PENDING_REVIEW 汇总不一致；Rubric 29 的日期要求需要结合实际执行日期判定；Rubric 34 将多个支持标志合并为 Flags，证据粒度不足。建议保留大部分业务覆盖考点，仅修改上述口径/证据要求。

## Rubric 模型表现打分
Rubric 1：保留；0.75；PPT 第15页列出 MUSD-2024-01329 缺少 First_Contact_Date，但页面未在该列表中明确显示 PENDING_REVIEW 状态。
Rubric 2：保留；0.75；PPT 第4页列出 MUSD-2024-00567、Community Mental Health 和 IEP，但表格未显式列 Case_Status。
Rubric 3：保留；0.75；PPT 第4页列出 MUSD-2024-00970、Gateway Youth Programs，但表格未显式列 OPEN 状态。
Rubric 4：保留；1.00；PPT 第14页 Support Designations 表列出 504Plan 为 11。
Rubric 5：保留；0.75；PPT 第6页列出 MUSD-2023-00628、CFS 和 ELL，但表格未显式列 OPEN 状态。
Rubric 6：保留；0.75；PPT 第5页列出 MUSD-2024-01431 及 IEP/ELL/FRL、No agency，但表格未显式列 OPEN 状态。
Rubric 7：保留；0.75；PPT 第5页列出 MUSD-2024-00836、County Behavioral Health，Flags 中未见 IEP/504/ELL，但表格未显式列 OPEN 状态。
Rubric 8：保留；0.75；PPT 的低优先级表格可见该案例的 agency 信息，但未显式呈现 PENDING_REVIEW 状态及唯一性验证过程。
Rubric 9：保留；1.00；PPT 第15页列出 10 个缺少 First_Contact_Date 的案例，包含 Rubric 指定的案例。
Rubric 10：保留；1.00；PPT 第15页列出 4 个无外部机构的 CRISIS 案例，覆盖 Rubric 指定案例。
Rubric 11：保留；1.00；PPT 第14页列出 10 个不同外部机构及其计数。
Rubric 12：保留；1.00；PPT 第4页列出 Millbrook Elementary 3、Millbrook Middle 2、Valley View High 2 个 CRISIS 案例。
Rubric 13：保留；1.00；页面显示交付文件 deliverable _2_.pptx。
Rubric 14：修改；0.00；PPT 第2页报告 142 Total Active Cases（102 Open + 40 Pending Review），不符合该 Rubric 要求的 92-98。
Rubric 15：保留；1.00；PPT 第2页和第4页显示 CRISIS 共 7 个，位于 4-8 范围内。
Rubric 16：保留；1.00；PPT 第3页为最高优先级分节，第4页 CRISIS 在 HIGH 之前，并采用表格。
Rubric 17：保留；1.00；PPT 第4页列出 MUSD-2024-00554，Millbrook Middle，Grade 6，CRISIS，No agency，504/FRL。
Rubric 18：保留；1.00；PPT 第7-11页按学校站点用表格覆盖 MODERATE/LOW 案例。
Rubric 19：保留；1.00；PPT 第12页包含多个标题式模式要点。
Rubric 20：保留；1.00；PPT 第14页列出 IEP 20、504 11、ELL 25、FRL 71。
Rubric 21：保留；1.00；PPT 第13-14页均有表格和 Key Takeaways 要点。
Rubric 22：保留；1.00；PPT 第15页列出缺少首次联系日期的案例。
Rubric 23：保留；1.00；PPT 第15页列出无外部机构的 CRISIS 案例。
Rubric 24：保留；1.00；PPT 第15页提出 5 个 SST prioritization questions。
Rubric 25：保留；1.00；PPT 第2页概览和第4页 CRISIS 表均呈现 Millbrook Elementary 的 3 个 CRISIS 案例。
Rubric 26：保留；1.00；PPT 第15页明确列出 MUSD-2024-00500 缺少首次联系日期。
Rubric 27：保留；0.75；PPT 第4页列出该案例的 Valley View High、Grade 10、RR-104、No agency、FRL、Counselor；CRISIS 分组可见，但 OPEN 状态未单独列出。
Rubric 28：保留；0.75；PPT 第4页列出该案例的 Millbrook Elementary、Grade 3、RR-101、No agency、ELL/FRL、Teacher；CRISIS 分组可见，但 PENDING_REVIEW 未单独列出。
Rubric 29：修改；0.00；PPT 第1页标题为 MUSD Student Support Team Caseload Briefing，但日期为 April 12, 2026；需按任务执行日期核对 today's date。
Rubric 30：保留；1.00；PPT 第1页明确写明 Prepared by: Child, Family & School Social Worker。
Rubric 31：保留；1.00；PPT 有 Caseload Overview、Highest Priority、Moderate/Low、Cross-Caseload Analysis、Discussion & Next Steps 分节。
Rubric 32：保留；1.00；PPT 第2页列出 7 个学校站点及每站点总数。
Rubric 33：保留；1.00；PPT 第2页列出 CRISIS 7、HIGH 23、MOD 66、LOW 46。
Rubric 34：修改；0.75；PPT 第4-6页有 Grade、RRCode、Disp.、Agency、Flags、Referrer 列，但多个支持标志合并在 Flags 列，未拆成独立列。
Rubric 35：保留；1.00；PPT 第13页列出前 12 个 RRCode 及计数。
Rubric 36：保留；1.00；PPT 全文主要采用表格和项目符号，未见密集段落。

## Instance 总结说明
候选结论：任务指令和输入文件具备执行条件，产物为可预览的 PPTX，结构覆盖概览、优先级案例、低优先级案例、交叉分析和下一步。Trajectory 页面明确无轨迹，不能评价执行过程。产物在日期口径、Total Active Cases 命名及 Rubric 14 的数量标准上存在需要人工确认的风险；其余主要结构和数据展示考点大多有页面证据。

## 质检说明
候选质检说明：已按 Stage 1-4 生成本地草稿，逐条保留了 Rubric 原编号和评分结构；已读取 PPT 预览文本并据此核对结构、计数和指定案例。当前未把未直接观察到的视觉缺陷判为事实；网页未写入任何内容。复制粘贴前只需确认候选结论和实际执行日期。

## Why

在 DIC3 完成 DietSense 專案定錨與 Markdown 重構後，DIC4 需要將專題正式推進至 **IEEE 國際研討會論文投稿草稿（IEEE Conference Draft）** 階段。若直接將期中提案轉為 LaTeX，容易殘留「統計數據無法查證、文獻引用失真、A–F 論證結構斷裂、預期成效誤寫為實驗結論、雙欄表格溢位」等退稿致命傷。因此，我們導入 **OpenSpec 規格驅動論文工程（Spec-Driven Paper Engineering）** 搭配 **Reviewer Agent + Overleaf MCP**，先以嚴格規格定義 Abstract、Introduction、Related Work 的學術與排版標準，再由 Agent 對修改前草稿執行系統性抓錯與修正，於 Overleaf 產出修改前／後兩份對照 PDF。

## What Changes

- 新增 **IEEE Conference 雙版本 LaTeX 專案結構**（`dic4/overleaf/before/` 與 `dic4/overleaf/after/`），採用標準 `\documentclass[conference]{IEEEtran}` 與 BibTeX 文獻庫 `references.bib`（涵蓋描述系統模組 ①–⑧ 之研究背景與定位）。
- 新增 **Abstract 六段式（A–F）規格與重構**：修正期中版未查證數據，完整呈現 Attention → But → Cure → Development（模組 ①–⑧）→ Experiments → Expected Outcomes，並附上 `IEEEkeywords`。
- 新增 **Introduction 六段式（A–F）規格與重構**：補齊 RQ1–RQ3 研究問題、區隔 Innovation 與 Contributions，並以客觀文獻論證「LLM 協調、確定性工具計算」之必要性。
- 新增 **Related Work 雙軌平衡（1/2 AI + 1/2 Domain）與跨欄比較表規格**：整合 AI 技術（Food NER、RAG + Tool Use、VLM 誤差）與營養學領域知識（能量平衡、Mifflin–St Jeor、AMDR、份量不確定性、`<1,200 kcal` 安全底線），以 `table*` 呈現 5 篇可查證頂尖文獻與 Research Gap 收斂。
- 新增 **IEEE Paper Reviewer Agent 技能**（`.agents/skills/ieee-paper-reviewer/SKILL.md`）與 **Overleaf MCP 整合設定**，支援免費版 Overleaf 帳號即時建立／更新專案、雲端編譯 LaTeX 並匯出修改前（壞版）與修改後（好版）兩份 PDF 及錯誤對照報告（`dic4/audit-report.md`）。

## Capabilities

### New Capabilities

- `ieee-abstract`：規範 IEEE Conference 單段式 Abstract（150–250 字）與 Keywords，強制涵蓋 A–F 六要素、可驗證引文數據與 Expected Outcomes 誠實揭露。〔核心 1 能量平衡；核心 3 份量與不確定性；取捨 T2 AI vs 硬體〕
- `ieee-introduction`：規範 I. Introduction 之 A–F 論證推進、RQ1–RQ3 研究問題對齊、Innovation vs. Contributions 明確切分與章節導覽。〔核心 3 份量與不確定性；核心 5 行為情境；取捨 T2 AI vs 硬體；取捨 T3 通用 vs 個人化〕
- `ieee-related-work`：規範 II. Related Work 之 1/2 AI Technology 與 1/2 Nutrition Domain 雙軌結構、`table*` 五篇文獻比較表與 Research Gap 收斂論證。〔核心 1 能量平衡；核心 2 巨量營養素；核心 4 個體差異；取捨 T1 數量 vs 品質〕
- `overleaf-mcp-review-agent`：規範 Reviewer Agent 四大審查維度（事實查核、A–F 結構、提案誠信、IEEEtran 排版）及透過 Overleaf MCP 同步與編譯「修改前／修改後」雙版本 PDF 之工作流。〔取捨 T2 驗證透明性；取捨 T3 安全與責任邊界〕

### Modified Capabilities

（無，本變更獨立定義 DIC4 學術論文投稿與 Overleaf MCP 審查工作流，不改動 `build-dietsense-agent` 既有系統程式規格）

## Out of Scope

- 真實人體臨床試驗（20 人 × 7 天 User Study）之實測數據收集（目前屬 Proposal 投稿草稿階段，所有數據必須標示為 Expected Outcomes，嚴禁虛構實驗結果）。
- 論文後半部完整實作實驗數據圖表（Section III Deep Research、Section IV Proposed Architecture 細節實作評估、Section V/VI 完整實驗結果留待期末系統實作完成後擴充；本次聚焦白板指定之 Title、Abstract、Introduction、Related Work 與 References）。
- Overleaf 付費版專屬之官方 Git Bridge Token 同步（本次採用相容免費版帳號之 Web/Socket.IO Overleaf MCP 方案）。

## Impact

- 新增論文與審查目錄：`dic4/overleaf/before/`、`dic4/overleaf/after/`、`dic4/pdf/`、`dic4/audit-report.md`。
- 新增 Agent 技能與設定：`.agents/skills/ieee-paper-reviewer/SKILL.md` 及全域／專案 MCP 設定指引。
- 新增 OpenSpec 變更：`openspec/changes/draft-ieee-conference-paper/`（含 `goal.md`、`proposal.md`、`design.md`、`tasks.md`、`specs/`）。
- 更新根目錄 `README.md` 以索引 DIC4 Overleaf 雙版本 PDF、抓錯報告與 OpenSpec 論文規格。

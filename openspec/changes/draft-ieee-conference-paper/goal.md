# Goal — DIC4: DietSense IEEE Conference Paper Draft via Overleaf MCP & OpenSpec

## 1. 核心目標 (Primary Goal)

將 **DietSense**（對話式、資料錨定、安全導向之飲食熱量分析 Domain AI Agent）由期中／DIC3 提案轉化為符合 **IEEE Conference (`IEEEtran`, two-column)** 投稿標準之英文學術論文草稿（聚焦 **Abstract、I. Introduction、II. Related Work、References**），並透過 **AI Reviewer Agent + Overleaf MCP + OpenSpec** 規格驅動流程，完成從「修改前（含典型研究與排版瑕疵之壞版）」到「修改後（查證嚴謹、結構完整之好版）」的自動化審查、修正與雙版本 PDF 產出。

## 2. 兩大交付物與驗收指標 (Deliverables & Acceptance Criteria)

| 交付編號 | 交付項目 | 驗收標準 (Verification Criteria) |
|:---:|:---|:---|
| **D1** | **Overleaf IEEE Conference Paper（修改前／後雙 PDF + 抓錯報告）** | 1. **修改前 PDF (`DietSense_IEEE_Draft_Before.pdf`)**：忠實呈現期中初稿直接轉寫 LaTeX 時的典型錯誤（未查證統計數據、虛構或不可考文獻、Abstract/Introduction A–F 缺漏、缺 RQ1–RQ3、將預期成果寫成已實測結果、IEEE 雙欄表格溢位與引用格式錯誤）。<br>2. **Agent 審查與抓錯報告 (`dic4/audit-report.md`)**：由專屬審查 Agent 依 OpenSpec 規格逐條定位錯誤、分類嚴重度並給出修正對照。<br>3. **修改後 PDF (`DietSense_IEEE_Draft_After.pdf`)**：100% 符合 A–F 六段式結構、20 篇真實可查證 BibTeX 文獻、Expected Outcomes 嚴謹表述、`IEEEtran` 雙欄零編譯錯誤、跨欄 `table*` 完整排版，並同步至 Overleaf 專案。 |
| **D2** | **OpenSpec 論文投稿規格結構上 GitHub** | 1. 於 GitHub 儲存庫完整呈現 `openspec/changes/draft-ieee-conference-paper/`（包含 `goal.md`、`proposal.md`、`design.md`、`tasks.md` 與 `specs/` 四大能力規格）。<br>2. 通過 `openspec validate draft-ieee-conference-paper --strict` 嚴格驗證，零錯誤。 |

## 3. 對齊專題架構與領域核心 (Alignment with DietSense A–F & Mindsets)

- **架構錨定**：論文所述系統完整對應 DietSense 八大模組（① User Scenario → ② Input Processing → ③ Planner Agent → ④ Multi-Source Retrieval → ⑤ Deterministic Analytics → ⑥ Domain Rules → ⑦ Recommendation → ⑧ Interval Output）。
- **核心原則貫穿**：全文論證緊扣 *"LLM orchestrates, deterministic domain tools compute, rules decide safety"*，確保 AI 技術與營養學領域知識 1:1 平衡呈現。

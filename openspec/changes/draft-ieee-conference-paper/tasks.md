# Tasks — DIC4 Overleaf IEEE Draft & OpenSpec Workflow

## 1. OpenSpec 論文規格與審查 Agent 建置（涵蓋系統模組 ①–⑧ 論述規範）

- [x] 1.1 [①–⑧] 建立 `openspec/changes/draft-ieee-conference-paper/`（含 `goal.md`、`proposal.md`、`design.md`、`tasks.md` 與 4 個 `specs/*/spec.md`）；驗證：`openspec validate draft-ieee-conference-paper --strict` 通過
- [x] 1.2 [①–⑧] 建立專屬論文審查技能 `.agents/skills/ieee-paper-reviewer/SKILL.md`，定義 A–F 結構、數據查核、提案預期成果語態與 `IEEEtran` 雙欄排版四維度審查規則；驗證：技能檔具備完整 YAML frontmatter 與可執行檢查表
- [x] 1.3 [①–⑧] 安裝並設定免費版相容之 `@netique/overleaf-mcp` 於全域 MCP 設定 `~/.gemini/config/mcp_config.json`，完成瀏覽器登入驗證；驗證：`npx @netique/overleaf-mcp status` 顯示已登入狀態

## 2. 修改前（壞版）IEEE Conference 草稿建置與問題重現

- [x] 2.1 [①–⑧] 建立 `dic4/overleaf/before/main.tex`（依期中原始提案轉寫為 `IEEEtran`，保留未查證統計數據、缺漏之 A–F 標記與 RQ、未驗證之 `[1]–[5]` 文獻表、預期成果語態瑕疵與單欄表格溢位問題）；驗證：可於 Overleaf 編譯出呈現排版與內容問題之對照基準

## 3. Agent 審查抓錯與修改後（好版）IEEE Conference 定稿

- [x] 3.1 [①–⑧] 執行 `ieee-paper-reviewer` 審查流程，針對 `before/main.tex` 產出結構化抓錯與修正對照報告 `dic4/audit-report.md`；驗證：報告完整列出所有事實、A–F 結構、領域邏輯與 LaTeX 排版錯誤及修正方案
- [x] 3.2 [①②③④⑤⑥⑦⑧] 撰寫 `dic4/overleaf/after/references.bib`，收錄 20 篇經 DOI/PMID/官方來源查證之真實文獻（WHO、NAHSIT、SMARTER、Hall、Poslusna、Evenepoel、Mifflin–St Jeor、IOM、Fridolfsson、NutriBench、ChatDiet、TFDA、USDA 等）；驗證：所有 `\cite{}` 鍵值 100% 對應且無未引用孤立條目或問號 `[?]`
- [x] 3.3 [①–⑧] 撰寫 `dic4/overleaf/after/main.tex` 之 Title、Author Block 與 **Abstract（A–F 六段式單段摘要 + IEEEkeywords）**；驗證：字數介於 150–250 字，完整覆蓋 A–F 且 Expected Outcomes 明確標示為預期目標（如 `>85%` within `±20%`、`~60%` logging time reduction、`SUS > 70`）
- [x] 3.4 [①②③④⑤⑥⑦⑧] 撰寫 `dic4/overleaf/after/main.tex` 之 **Section I. Introduction（A–F 結構 + RQ1–RQ3 + Paper Organization）**，完整論述模組 ①–⑧「LLM 協調、確定性工具計算、規則安全守門」三大創新與四項預期貢獻；驗證：所有統計數字與文獻編號 100% 對齊 `references.bib`
- [x] 3.5 [②③④⑤⑥⑦] 撰寫 `dic4/overleaf/after/main.tex` 之 **Section II. Related Work**（1/2 AI Technology：Food NER、RAG & Tool Agents、Multimodal VLM 誤差；1/2 Nutrition Domain：Energy Balance & Mifflin–St Jeor、AMDR、Portion Uncertainty、`<1,200 kcal` Safety Guardrails），含跨雙欄 `table*` 五篇文獻比較表與 Research Gap 收斂；驗證：雙欄排版無超界（Overfull `\hbox` 獲得控制）

## 4. Overleaf 雲端同步、雙 PDF 編譯與品質評估（Expected Outcome Metrics Verification）

- [x] 4.1 [①–⑧] 透過 Overleaf MCP 建立／同步 Overleaf 專案並觸發雲端 LaTeX 編譯，匯出 **修改前 PDF**（`dic4/pdf/DietSense_IEEE_Draft_Before.pdf`）與 **修改後 PDF**（`dic4/pdf/DietSense_IEEE_Draft_After.pdf`）；驗證：兩份 PDF 檔案皆存在、頁數與內容正確可開啟
- [x] 4.2 [①–⑧] 執行論文品質指標驗收（評估任務）：確認修改後版本達成 (a) 未查證數據殘留數 = 0、(b) Abstract 與 Introduction 之 A–F 結構完整率 = 100%、(c) 預期成效誠實標示率 = 100%（無偽造實測數據）、(d) LaTeX 致命編譯錯誤數 = 0 且未解析引用 `[?]` = 0；驗證：將檢核結果寫入 `dic4/audit-report.md` 驗收表
- [x] 4.3 [①–⑧] 更新根目錄 `README.md` 新增 DIC4 專區索引（連結 Overleaf 專案資訊、修改前／後 PDF、抓錯報告與 OpenSpec 論文規格路徑），執行 `git commit` 與 `git push origin main`；驗證：`git status` 乾淨且遠端 `IOT_DIC3` 儲存庫可見完整 OpenSpec 與 DIC4 成果

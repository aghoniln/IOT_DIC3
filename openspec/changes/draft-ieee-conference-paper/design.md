# Design — IEEE Conference Paper Authoring & Overleaf MCP Review Workflow

## Context

- **背景**：DIC4 要求以 DIC3 已定錨之 **DietSense** 專題為基礎，結合 **OpenSpec** 與 **Agent + Overleaf MCP (LaTeX)**，完成投往 IEEE Conference 之論文草稿（聚焦 Abstract、Introduction、Related Work、References），並繳交「修改前（壞版）」與「修改後（好版）」兩份 PDF 以及 GitHub 上的 OpenSpec 規格結構。
- **現況**：儲存庫已有期中原始文稿（`myplan/期中Proposal_熱量AI_Agent-文字擷取.md`）與 DIC3 查證後之 Markdown 文稿（`docs/02`、`docs/04`、`docs/05`、`docs/references.md`），但尚無 `IEEEtran` LaTeX 原始碼、尚無自動化論文審查 Agent 技能，亦尚未串接免費版 Overleaf MCP。
- **約束**：
  1. 使用者採用免費版 Overleaf 帳號（無付費 Git Bridge），MCP 必須支援 Session Cookie / Web Socket API。
  2. 提案階段嚴禁將 Expected Outcomes 寫成已完成之實驗數據。
  3. 論文所述架構須維持與課程規範 ①–⑧ 八模組一致。

## Goals / Non-Goals

**Goals:**
- 建立可重現之「OpenSpec 規格定義 → 修改前初稿建置 → Agent 自動抓錯 → 修改後修正定稿 → Overleaf MCP 雲端編譯雙 PDF」閉環工作流。
- 讓「修改前 vs. 修改後」的差異具備真實學術教育意義（涵蓋數據查核、文獻真實性、A–F 結構、RQ 明確性、提案誠信、IEEEtran 雙欄排版六大類共 12+ 項具體錯誤）。
- 確保 `openspec validate draft-ieee-conference-paper --strict` 100% 通過並完整呈現於 GitHub。

**Non-Goals:**
- 不在論文中捏造尚未執行的 500 筆資料集實測結果或 20 人 User Study 統計檢定 p-value。
- 不依賴商業付費版 Overleaf Git Integration。

## Decisions

### D1. 採用 `@netique/overleaf-mcp` 作為免費版 Overleaf MCP Server
- **理由**：`@netique/overleaf-mcp` 直接透過 Overleaf Web / Socket.IO API 通訊，支援免費版帳號，且提供 `npx @netique/overleaf-mcp login` 互動式瀏覽器登入自動擷取工作階段 Cookie（無須將機密 Cookie 硬編碼進 Git 設定檔），並內建 `create_project`、檔案讀寫、`compile` 遠端 LaTeX 編譯與 PDF 下載工具。
- **替代方案**：
  - `mjyoo2/OverleafMCP`（需付費版 Overleaf Git Token，免費帳號無法使用）。
  - `overleaf-mcp-plus`（需手動開 F12 複製 `overleaf_session2` 貼入環境變數，作為備援方案保留）。

### D2. 以「期中原始提案直譯版」作為【修改前（壞版）】，對比「OpenSpec 查證重構版」作為【修改後（好版）】
- **理由**：直接使用專題真實演進過程中的期中瑕疵（如「WHO 2025 全球 10 億肥胖」、「Lancet 2025 43%」、「MyFitnessPal 錯誤率 ~30%」、Article Summary Table 中無法查證的 `[1]–[5]` 論文、缺少 RQ1–RQ3、預期成果語態混淆，以及初學者常見之雙欄表格超出邊界、直引號 `"`、連字號 `-` 與 `\cite` 未連結 BibTeX 等 LaTeX 錯誤），最能具體展現 Agent 審查與 OpenSpec 規格守門的價值。
- **替代方案**：隨意製造拼字錯誤（過於表面，無法體現 A–F 研究方法論與領域查證深度）。

### D3. 打造專案級 `.agents/skills/ieee-paper-reviewer/SKILL.md` 審查代理人技能
- **理由**：將審查規則結構化為四大檢查表（G1 事實與文獻查證、G2 Abstract & Introduction A–F 六段式完整性、G3 Domain AI Agent 架構 ①–⑧ 與提案誠信、G4 IEEEtran LaTeX 排版規範），使 Agent 在讀取 Overleaf 或本地 `.tex` 時能輸出標準化錯誤清單（含檔案行號、違反之 OpenSpec Requirement、問題說明與修正前後對照）。

### D4. Overleaf 專案與本地 Git 雙軌同步結構
- 本地儲存庫於 `dic4/overleaf/before/` 與 `dic4/overleaf/after/` 完整保存兩套獨立可編譯之 `main.tex` 與 `references.bib`，編譯產出之兩份 PDF 存放於 `dic4/pdf/DietSense_IEEE_Draft_Before.pdf` 與 `dic4/pdf/DietSense_IEEE_Draft_After.pdf`，方便助教與教授在 GitHub 直接檢視原始碼、抓錯報告與最終 PDF，同時於 Overleaf 雲端保留專案供線上檢閱。

## Risks / Trade-offs

- **[Overleaf 免費版雲端編譯逾時或連線中斷]** → 保持精簡標準套件（`cite`、`amsmath`、`booktabs`、`tabularx`、`array`、`url`、`hyperref`），避免肥大 TikZ 圖套件拖慢編譯；若網路抖動可重試 MCP `compile` 工具。
- **[雙欄 `IEEEtran` 中 Article Summary Table 欄位過多導致溢位]** → 於修改後版本採用跨雙欄浮動環境 `\begin{table*}[t] ... \end{table*}` 搭配 `\renewcommand{\arraystretch}{1.15}` 與固定寬度 `p{...}` / `tabularx` 欄位，確保視覺整齊不超界。
- **[Session Cookie 過期]** → 僅保存在本機使用者設定目錄，絕不提交至 GitHub；若過期執行一次 `npx @netique/overleaf-mcp login` 即可刷新。

## Migration Plan

1. 建立 `openspec/changes/draft-ieee-conference-paper/` 並通過 `--strict` 驗證。
2. 建立 `.agents/skills/ieee-paper-reviewer/SKILL.md` 並配置 `@netique/overleaf-mcp` 至 `~/.gemini/config/mcp_config.json`。
3. 產出 `before/` 與 `after/` 雙版本 IEEE LaTeX 檔案與 `dic4/audit-report.md`。
4. 透過 Overleaf MCP 登入、上傳編譯並取回兩份 PDF 至 `dic4/pdf/`。
5. 提交所有變更並推送到 GitHub `origin/main`。

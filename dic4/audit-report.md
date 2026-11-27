# DIC4 Agent 論文審查與抓錯修正對照報告 (Audit & Remediation Report)

> **審查執行者**：`ieee-paper-reviewer` Agent Skill + OpenSpec (`draft-ieee-conference-paper`)
> **審查對象**：`dic4/overleaf/before/main.tex`（Overleaf 專案：[`DIC4_DietSense_IEEE_Before`](https://www.overleaf.com/project/6b09ca82ff29986c188c989e)）
> **修正產出**：`dic4/overleaf/after/main.tex` + `references.bib`（Overleaf 專案：[`DIC4_DietSense_IEEE_After`](https://www.overleaf.com/project/6b09cada1f0f7cdcb5e705c4)）
> **對應 PDF**：
> - **修改前（壞版）**：[`dic4/pdf/DietSense_IEEE_Draft_Before.pdf`](pdf/DietSense_IEEE_Draft_Before.pdf)（2 頁，含 6 則 Overleaf Review Panel 批註）
> - **修改後（好版）**：[`dic4/pdf/DietSense_IEEE_Draft_After.pdf`](pdf/DietSense_IEEE_Draft_After.pdf)（4 頁，0 Error / 0 `[?]`）

---

## 1. 總覽摘要 (Executive Summary)

依據 OpenSpec 變更提案 [`openspec/changes/draft-ieee-conference-paper/`](../openspec/changes/draft-ieee-conference-paper/) 所定義之四大審查門檻（`[FACT]` 事實與引文查證、`[STRUCT]` A–F 結構完整度、`[HONESTY]` 提案誠信與領域邊界、`[LATEX]` `IEEEtran` 雙欄排版規範），審查 Agent 於【修改前（壞版）】草稿中共檢出 **8 大類核心缺陷（3 項 Critical、4 項 Major、1 項 Minor）**，並於【修改後（好版）】100% 修正完畢。

| 錯誤編號 | 審查門檻 | 嚴重度 | 缺陷摘要 | 違反之 OpenSpec Capability | 狀態 |
|:---:|:---:|:---:|:---|:---|:---:|
| **ERR-01** | `[FACT]` | 🔴 Critical | Abstract 與 Intro 引用多項無法查證或失真數據（WHO 2025 10 億、Lancet 43%、85% 30 天放棄、MyFitnessPal 30% 錯誤率） | `ieee-abstract`, `ieee-introduction` | ✅ 已修正 |
| **ERR-02** | `[FACT]` | 🔴 Critical | Related Work 文獻表 `[1]–[5]` 無真實作者／期刊／DOI，且內文含未定義引用 `\cite{vanhorn2024}` 編譯出 `[?]` | `ieee-related-work`, `overleaf-mcp-review-agent` | ✅ 已修正 |
| **ERR-03** | `[HONESTY]` | 🔴 Critical | 提案階段將未執行之實驗數據寫成已完成實測結論（*"achieves >85% accuracy..."*），且宣稱由 LLM 直接估算熱量 | `ieee-abstract`, `overleaf-mcp-review-agent` | ✅ 已修正 |
| **ERR-04** | `[STRUCT]` | 🟠 Major | Abstract 缺少通用 LLM 量化誤差證據、未涵蓋安全守門指標，且遺漏 `\begin{IEEEkeywords}` 關鍵字區塊 | `ieee-abstract` | ✅ 已修正 |
| **ERR-05** | `[STRUCT]` | 🟠 Major | Introduction 缺乏研究問題（RQ1–RQ3）、Innovation 與 Contributions 內容重疊，且缺少 Paper Organization 導覽段 | `ieee-introduction` | ✅ 已修正 |
| **ERR-06** | `[STRUCT]` | 🟠 Major | Related Work 領域知識僅列條列名詞（缺 Mifflin–St Jeor、AMDR、`<1,200 kcal` 安全文獻），表後缺乏 Research Gap 收斂 | `ieee-related-work` | ✅ 已修正 |
| **ERR-07** | `[LATEX]` | 🟠 Major | 8 欄式 Article Summary Table 誤用單欄 `\begin{table}[h]` 與剛性 `tabular`，導致嚴重超出雙欄邊界（Overfull `\hbox` 撞欄） | `ieee-related-work`, `overleaf-mcp-review-agent` | ✅ 已修正 |
| **ERR-08** | `[LATEX]` | 🟡 Minor | 全文誤用直引號 `"..."`、數字範圍誤用單連字號 `-`、正負號寫成純文字 `+-20%`，且手動排 `\thebibliography` 未用 BibTeX | `overleaf-mcp-review-agent` | ✅ 已修正 |

---

## 2. 逐項抓錯與修正前後對照 (Detailed Error Analysis & Diff)

### ERR-01 `[FACT]` 未查證之流行病學、市場與商業軟體錯誤率數據
- **位置**：`before/main.tex` Abstract & Section I-A / I-C / I-D
- **修改前（壞版）問題片段**：
  > *"According to a 2025 WHO report, over 1 billion people worldwide live with obesity... Taiwan MOHW 2025 survey shows 47.9% of adults are overweight or obese, with medical costs exceeding NT\$50 billion... 85% of users abandon tracking within 30 days... MyFitnessPal suffers from a high database error rate (~30%)."*
- **問題診斷**：上述數字來自早期 LLM 生成之期中草稿，年份與數值拼湊失真，口試或審稿時無法對應原始報告。
- **修改後（好版）修正方案**：
  - 全球盛行率改引 **WHO 官方 Fact Sheet (2024)**：全球 **26 億成人（45%）過重，其中 9.4 億（16%）肥胖** `\cite{who2024obesity}`。
  - 臺灣盛行率改引 **衛福部國健署 NAHSIT 2017–2020 報告**：成人過重及肥胖盛行率 **50.3%** `\cite{nahsit2021}`。
  - 遵循率下降改引 **SMARTER 12 個月臨床試驗（Burke et al., *Obesity* 2025）**：自我監測遵循率隨時間呈非線性下降 `\cite{burke2025smarter}`；自報攝取誤差引用 **Poslusna et al. (2009)** 之 **18%–54% 低報率** `\cite{poslusna2009misreporting}`。
  - MyFitnessPal 改引 **Evenepoel et al. (*JMIR* 2020)** 實證研究：清理後總熱量相關性高（$r=0.96$），真正限制在於手動輸入負擔與在地複合菜覆蓋不足 `\cite{evenepoel2020myfitnesspal}`。

---

### ERR-02 `[FACT]` 虛構／不可考之文獻比較表與未解析引用 `[?]`
- **位置**：`before/main.tex` Section I-B (`\cite{vanhorn2024}`), Section II Table I (`[1]–[5]`), `\begin{thebibliography}`
- **修改前（壞版）問題片段**：
  - 內文呼叫 `\cite{vanhorn2024}`，但參考文獻未定義，導致 PDF 出現粗體 **`[?]`**。
  - Table I 列出 `[1] 2025 GPT-4 + RAG (82% accuracy)`、`[3] 2025 LLaMA-3 Fine-tuned MyFitnessPal (43% error reduction)`、`[5] 2025 YOLOv8 + ResNet-50 50k Taiwanese food images` 等無作者、無會議／期刊名稱之不可查證條目。
- **修改後（好版）修正方案**：
  - 建立標準 BibTeX 資料庫 [`after/references.bib`](overleaf/after/references.bib)，收錄 **20 篇具真實作者、期刊／頂會名稱與年份之權威文獻**。
  - Table I 全數替換為 5 篇可查證代表作：**Fridolfsson et al. (2025, *Curr. Dev. Nutr.*, PMID: 41081011)**、**Hua et al. / NutriBench (ICLR 2025)**、**Yang et al. / ChatDiet (*Smart Health* 2024)**、**Evenepoel et al. (*JMIR* 2020)**、**Korpusik & Glass (*IEEE/ACM TASLP* 2017)**。

---

### ERR-03 `[HONESTY]` 提案誠信違規（將預期成果寫成實測結果）與架構邊界混淆
- **位置**：`before/main.tex` Abstract & Section I
- **修改前（壞版）問題片段**：
  > *"combining multi-source databases with LLM reasoning to automatically calculate calories... Experimental evaluation on 500 Taiwanese dishes and a 20-user 7-day study shows that DietSense achieves >85% calorie accuracy within +-20%..."*
- **問題診斷**：
  1. 尚未執行人體實驗與 500 筆實測，卻使用現在完成／實證語氣（*shows that DietSense achieves*），嚴重違反課程規範「不得虛構實驗結果」。
  2. 宣稱由 LLM 推理自動計算熱量，違反 DietSense 核心架構原則（LLM 直接算熱量會產生幻覺）。
- **修改後（好版）修正方案**：
  - 明確確立 **"LLM orchestrates, deterministic tools compute, rules decide safety"**，所有數值僅能由確定性工具產生並經 Response Guard 驗證。
  - 於 Abstract **F. Findings** 與 Section I 結尾明確標註所有指標皆為 **Expected Outcomes / Design Targets**（*"As a proposal-stage manuscript, all performance figures... are stated strictly as expected outcomes to be experimentally verified rather than reported empirical results."*）。

---

### ERR-04 `[STRUCT]` Abstract 結構缺漏與遺漏 `IEEEkeywords`
- **位置**：`before/main.tex` Abstract
- **問題診斷**：**But** 段未指出通用多模態 LLM 在熱量估算上的量化誤差（MAPE $\approx 35.8\%$），**Development / Findings** 未提及 `<1,200 kcal/day` 安全守門與 100% 資料來源揭露，且缺少 IEEE 會議論文必備之 `\begin{IEEEkeywords}`。
- **修改後（好版）修正方案**：重構為精準 **218 字單段式 A–F 摘要**，涵蓋六大步驟所有量化證據與預期指標，並補齊 7 個標準 `IEEEkeywords`（*Conversational AI agent, dietary assessment, large language models, retrieval-augmented generation, Taiwanese cuisine, uncertainty quantification, clinical safety guardrails*）。

---

### ERR-05 `[STRUCT]` Introduction 缺少 RQ1–RQ3、Innovation/Contributions 重複及缺章節導覽
- **位置**：`before/main.tex` Section I-E & I-F
- **問題診斷**：Innovation 與 Contributions 都在重複列舉「做了一個對話 Agent、整合台灣資料庫、提供區間」，未區分「方法論創新（How it differs）」與「具體交付產出（What we deliver）」，亦無明確 Research Questions。
- **修改後（好版）修正方案**：
  - **Innovation** 聚焦三大架構設計選擇：(1) LLM 協調／確定性工具計算 + Response Guard、(2) 份量與檢索不確定性區間傳遞 + 最多 2 輪最大資訊增益追問、(3) 規則式安全底線凌駕個人化目標。
  - 明確提出 **RQ1 (Accuracy)**、**RQ2 (Burden)**、**RQ3 (Safety & Transparency)**。
  - **Contributions** 聚焦四大可交付成果（8 模組繁中飲食 Agent、500 筆臺式外食標註集、多來源營養整合與區間管線、多維度評估框架），並補齊章節導覽段。

---

### ERR-06 `[STRUCT]` Related Work 領域深度不足與缺乏 Research Gap 收斂公式
- **位置**：`before/main.tex` Section II
- **問題診斷**：Domain Knowledge 僅用 4 行粗略條列帶過，缺乏能量平衡動態模型、Mifflin–St Jeor 適用邊界、IOM AMDR 比例與飲食失調防護文獻支撐；文獻表後直接結束，未推導出 Research Gap。
- **修改後（好版）修正方案**：擴充為完整 **II-A（AI Technologies：Food NER、RAG & Tool Agents、Multimodal VLM 35.8% MAPE）**、**II-B（Nutrition Domain：Hall 能量平衡與 Mifflin–St Jeor、IOM AMDR 45–65%/10–35%/20–35% 與 Atwater 4/4/9、Poslusna 18–54% 低報與 P10–P90 容器區間、`<1,200 kcal/day` 硬性安全攔截）** 及 **II-C（Literature Comparison & Research Gap Convergence）**。

---

### ERR-07 `[LATEX]` 單欄表格嚴重超界撞欄 (`Overfull \hbox`)
- **位置**：`before/main.tex` Table I
- **問題診斷**：在 `IEEEtran` 雙欄版面（單欄寬僅約 `3.5 in`）中使用 `\begin{table}[h]` 塞入 8 欄 `tabular`，造成整張表格橫向衝出右欄與頁面邊界（編譯日誌產生巨幅 `Overfull \hbox`）。
- **修改後（好版）修正方案**：改用跨雙欄浮動環境 `\begin{table*}[t]` 搭配 `tabularx`（總寬 `\textwidth`）、`booktabs`（`\toprule`、`\midrule`、`\bottomrule`）與自動換行欄位，完美貼合雙欄版面寬度。

---

### ERR-08 `[LATEX]` 標點符號、OT1 比較運算子亂碼（`¿`）、數學模式與 BibTeX 格式瑕疵
- **位置**：`before/main.tex` 全文
- **問題診斷**：在非數學模式下直接輸入 `>85%` 與 `> 70`（於預設 OT1 字型編碼渲染成倒問號 **`¿85%`** 與 **`¿ 70`**）、使用直引號 `"..."`（兩側皆渲染為右引號）、數值區間寫作 `18-54%`（連字號而非破折號 `--`）、誤差寫作 `+-20%` 而非 `$\pm 20\%$`。
- **修改後（好版）修正方案**：全面改為標準比較敘述或數學模式（*over 85%*, *above 70*, `$\pm 20\%$`）、`` ``...'' `` 引號、`18\%--54\%`、`$E_{\text{intake}} - E_{\text{expenditure}} = \Delta E_{\text{storage}}$`，並改由 `\bibliographystyle{IEEEtran}` + `\bibliography{references}` 自動產生標準 IEEE 引文格式。

---

## 3. 品質指標驗收表 (OpenSpec Verification Checklist)

| 驗收項目 | 修改前 (`before`) | 修改後 (`after`) | 目標門檻 | 判定 |
|:---|:---:|:---:|:---:|:---:|
| 未查證／失真統計數據數量 | 6 處 | **0 處** | = 0 | PASS |
| 未解析引用 `[?]` 或虛構文獻列 | 6 處 (`[?]` × 1 + 虛構表 × 5) | **0 處**（20 篇全查證） | = 0 | PASS |
| Abstract A–F + `IEEEkeywords` 完整度 | 部分缺漏（無 Keywords） | **100%（218 字 + 7 Keywords）** | 100% | PASS |
| Introduction A–F + RQ1–RQ3 + Organization | 缺 RQ 與 Organization | **100% 完整** | 100% | PASS |
| Related Work (1/2 AI + 1/2 Domain + `table*` + Gap) | 領域簡略、表格撞欄、缺 Gap | **100% 平衡且跨欄排版整齊** | 100% | PASS |
| 提案誠信（Expected Outcomes 明確標示率） | 誤寫為實測結果 | **100% 標示為預期成效** | 100% | PASS |
| Overleaf LaTeX 編譯錯誤數 | 0 Error（但含 `[?]` 與嚴重撞欄警告） | **0 Error, 0 Undefined Citations** | = 0 | PASS |

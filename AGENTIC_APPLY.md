# DietSense — Reasoning & Agentic AI / Foundation Models & LLMs

對應 OpenSpec `build-dietsense-agent` 的第一階段獨立原型，不覆寫原有 README、DESIGN 或 tasks。非完整 OpenSpec apply。

- Foundation Models & LLMs：`app/planner.py` 使用可指定模型的 OpenAI Chat Completions JSON 輸出，執行意圖與食物欄位抽取。模型需支援 JSON mode。
- Reasoning & Agentic AI：`app/agent.py` 狀態式流程、工具白名單、查詢失敗停止、最多兩次追問、記錄與查詢分流；回覆由程式直接組合，營養數值不經 LLM 生成。
- Data grounding：`app/retrieval.py` 使用本機 CSV 的精確唯一匹配，保留來源與版本；正式資料未附，請自行匯入。無資料不猜數字。
- Analytics：`app/analytics.py` 確定性熱量計算與區間基礎函式。

## 執行（Python 3.11+，標準函式庫）

PowerShell：

```powershell
python -m unittest discover -s tests -v
$env:OPENAI_API_KEY = '你的金鑰'
$env:DIETSENSE_MODEL = '你的帳號可用且支援 JSON mode 的模型 ID'
python -m app.main --data data/foods.csv
```

`foods.csv` 欄位：name,kcal_per_100g,source,source_id,version。請填入查證過的正式食品資料，不要使用測試假資料。API 呼叫會將使用者當前輸入傳送給模型服務商，請勿輸入個資或病歷；金鑰只設在環境變數，不提交 GitHub。

## 未完成 / 限制

原型採明確單一食材與公克重量；無份量表故拒絕未知重量，不把未校準區間當作統計信賴區間。未完成完整多來源 RAG、向量庫、複合菜、巨量營養素、BMR/TDEE、完整安全規則、資料持久化、多使用者、FastAPI/Streamlit、500 筆評估資料與真人研究。非醫療或正式營養服務。現有 OpenSpec tasks 不標為完成；待正式規格的各項驗收條件通過後再勾選。已提供單元測試，真實 LLM API 呼叫尚未驗證。

# Overlap matrix

這份矩陣把 `earnings-call-interpretation` 最容易混淆的鄰近 skills 拆開，避免 query stealing。

## 1. `financial-statement-analysis`

- Shared vocabulary:
  - 法說
  - guidance
  - margin
  - cash flow
  - KPI
- This skill wins when:
  - 使用者關心的是 management 敘事、Q&A、guidance、披露變化或逐字稿言外之意。
  - 問題核心是「這場 call 想傳達什麼、隱藏什麼、需要驗證什麼」。
- Neighbor wins when:
  - 任務重點是三表橋接、盈餘品質、附註、會計政策或財務紅旗。
  - 使用者要的是完整財報體質分析，而不是法說敘事解讀。
- Negative trigger to add:
  - 「三表」
  - 「盈餘品質」
  - 「附註」
  - 「會計政策」

## 2. `longdoc-evidence-reader`

- Shared vocabulary:
  - transcript
  - prepared remarks
  - Q&A
  - results package
- This skill wins when:
  - 使用者要的是法說解讀、訊號判讀與後續驗證。
  - 核心問題是「這代表什麼」，不是「在哪一段」。
- Neighbor wins when:
  - 使用者只要頁碼、段落、引用、逐段摘錄或證據鏈。
- Negative trigger to add:
  - 「頁碼」
  - 「citation only」
  - 「逐段整理」
  - 「找出哪裡提到」

## 3. `concept-alignment`

- Shared vocabulary:
  - Reg FD
  - MAR
  - Non-GAAP
  - APM
  - FPI
- This skill wins when:
  - 已經有具體公司或法說資料，要做實際解讀。
  - 制度背景只是用來校正，不是任務主體。
- Neighbor wins when:
  - 使用者先要制度背景、定義、近期監管變化或跨市場概念整理。
- Negative trigger to add:
  - 「先做概念對齊」
  - 「先不要分析公司」
  - 「先講規則差異」

## 4. `technical-documentation-writer`

- Shared vocabulary:
  - summary
  - report
  - memo
- This skill wins when:
  - 使用者還沒有完成法說分析，核心價值在判讀本身。
- Neighbor wins when:
  - 使用者已經有分析結論，只要改寫成 memo、報告或 FAQ。
- Negative trigger to add:
  - 「改寫成 memo」
  - 「整理成報告」
  - 「潤稿」

## 5. `slide-content-planner`

- Shared vocabulary:
  - key takeaways
  - investor presentation
  - storyline
- This skill wins when:
  - 使用者仍在判斷訊號、口徑與風險。
- Neighbor wins when:
  - 已有分析結論，下一步是安排簡報敘事與逐頁內容。
- Negative trigger to add:
  - 「做成 deck」
  - 「規劃逐頁」
  - 「投影片大綱」

## Boundary test prompts

- 本 skill 應接：
  - "幫我解讀這場法說會，重點看 Q&A 有沒有迴避 AI capex 問題。"
  - "比較兩季 earnings call，guidance 跟 KPI 揭露有沒有轉弱。"
  - "看這份 results package，management 是否在用 constant currency 淡化名目成長。"

- 鄰近 skill 應接：
  - `financial-statement-analysis`:
    - "幫我從財報三表判斷毛利率改善是不是真實。"
    - "看現金流和淨利背離是不是有紅旗。"
  - `longdoc-evidence-reader`:
    - "把 transcript 裡所有提到 backlog 的段落列出來。"
    - "找出 prepared remarks 哪一段提到 margin guidance。"
  - `concept-alignment`:
    - "先整理 Reg FD 和 MAR 的差異，不要分析公司。"
    - "先說明 Non-GAAP 跟 APM 的背景。"

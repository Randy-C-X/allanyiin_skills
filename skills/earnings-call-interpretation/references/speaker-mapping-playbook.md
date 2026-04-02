# Speaker mapping playbook

這份 playbook 用來把法說會 transcript 從「整場摘要」升級成「逐發言者、逐主題、可回查數字」的分析結構，同時避免在整理過程中遺失重要資訊。

## 1. Build the speaker roster first

- 優先來源：
  - transcript 的 `Participants` / `Call Participants`
  - IR webcast / transcript 標頭
  - prepared remarks 與 Q&A 中的 speaker labels
- 每位 speaker 至少建立：
  - `name`
  - `section_presence`: prepared remarks、Q&A、operator / IR bridge、其他
  - `role_tag`: 企業最高管理者、企業財務管理者、企業業務管理者、法人 / 分析師、其他
  - `title_original`: 原始職稱，例如 CEO、CFO、Chief Commercial Officer、Analyst, Morgan Stanley
- 角色標籤規則：
  - CEO / Chair / President / Co-CEO：`企業最高管理者`
  - CFO / finance director / chief accounting or treasury-facing spokesperson：`企業財務管理者`
  - COO / CBO / segment head / regional or product sales leader：`企業業務管理者`
  - sell-side analysts、buy-side questioners、institutional investors：`法人 / 分析師`
  - operator、IR host、法務免責聲明朗讀者、未能判定者：`其他`
- 若一位 speaker 同時兼任多個管理職，優先標示最影響對外揭露責任的角色，並在 `title_original` 保留完整職稱。

## 2. Segment the transcript by speaker and section

- 先把 transcript 切成最小 `speaker turn`。
- 相鄰且同 speaker 的連續段落可合併，但以下情況不得合併：
  - 主題已切換
  - 從 prepared remarks 進入 Q&A
  - 數字口徑或時間維度改變
- 每段至少保留：
  - `speaker`
  - `section`
  - `topic`
  - `numbers`
  - `time_horizon`
  - `factor`
  - `source pointer`

## 3. Cluster topics before writing conclusions

- 先以主題相似性分群，再做解讀。常見主題包括：
  - demand / orders / bookings / backlog
  - revenue / margin / mix
  - capex / capacity / supply chain
  - geography / end-market / customer segment
  - KPI definition / disclosure changes
  - guidance / visibility / timing
  - regulation / tariffs / FX / macro
- 不要因為同一位 speaker 連續說話，就把無關主題硬塞進同一條結論。

## 4. Build the 3 x 2 matrix per speaker

- 每位 speaker 都要盡量映射到以下六格：
  - `現在 x 商機`
  - `現在 x 風險`
  - `短期（未來）x 商機`
  - `短期（未來）x 風險`
  - `長期（未來）x 商機`
  - `長期（未來）x 風險`
- 每一格至少保留：
  - `事實`: 原始說法濃縮，不改寫關鍵數字
  - `數字`: 金額、比率、區間、年增率、季增率、單位、期間
  - `解讀`: 為何落在此格
  - `source`: transcript / slide / filing / webcast
- 如果內容屬於背景事實、披露口徑或市場知識，且硬塞進六格會失真：
  - 不要硬塞
  - 另放到 `背景事實 / 口徑 / 市場知識索引`
- 時間維度判斷原則：
  - `現在`: 已發生、當季、目前已知狀態
  - `短期（未來）`: 下一季、下半年、未來 12 個月左右、近期能見度
  - `長期（未來）`: 多年期 roadmap、結構性需求、長期產業定位
- 因素維度判斷原則：
  - `商機`: 成長、改善、需求強、產品滲透、定價、效率、結構性利多
  - `風險`: 能見度下降、需求轉弱、執行風險、成本壓力、KPI 弱化、監管 / 匯率 / 供應鏈壓力

## 5. Preserve numeric fidelity

- 關鍵數字不得只保留大意，至少保留：
  - 數值
  - 單位
  - 期間
  - 比較基準
- 若 transcript 與 slides / filings 數字不一致：
  - 先以官方披露表格為準
  - transcript 數字保留為「口頭說法」
  - 明示差異，不可自行挑一個覆蓋另一個
- 若需要換算：
  - 先寫原始數字
  - 再寫換算結果與方法

## 6. Pair analyst questions with company answers

- Q&A 至少建立 `question -> answer` 對照，不要只整理回答。
- 每組對照至少保留：
  - `topic`
  - `analyst name / firm`
  - `company responder`
  - `question matrix cell`
  - `answer matrix cell`
  - `alignment`: 一致 / 部分一致 / 不一致 / 未正面回答
  - `attitude note`: 偏積極、偏保守、偏防禦、偏模糊，但必須附證據
- 常見不一致訊號：
  - analyst 明確追問短期風險，但公司改答長期商機
  - analyst 問具體數字，公司只給原則性說法
  - analyst 問單一市場，公司回答公司整體
  - 管理層要求 offline follow-up 或重複腳本

## 7. Run the second-pass synthesis

- 完成逐發言者切片後，再做四個固定視角：
  - `產業 -> 公司 -> 特定市場` 展望鏈
  - `長期投資人` 最在意的主題與答案
  - `短期投資人` 最在意的主題與答案
  - `法人 / 分析師觀點`：按主題列出提問者、態度與說法
  - `短期市場情緒評估`：訊息面偏正向、偏保守、混合或偏負向，以及原因
- 二次整理的目的是提升可讀性，不是刪減一手資訊；若二次整理與逐發言者筆記衝突，應以逐發言者筆記與原始來源為準。

## 8. Data-quality guardrails

- 沒有 speaker labels 時，不得假裝能做完整逐發言者分析；應明示限制並退回 section-based 分析。
- 不要把 operator、IR host 的流程性發言當成經營訊號。
- 不要只因為某位分析師問得強勢，就把其觀點寫成事實。
- 不要因為管理層在 prepared remarks 樂觀，就忽略 Q&A 中更保守的回答。
- 若 transcript 為第三方版本，speaker attribution 與數字都要提高警戒並回官方來源驗證。

## Minimal output pattern

```md
### 發言者清單與角色標籤
- Christophe Fouquet｜企業最高管理者｜prepared remarks, Q&A
- Roger Dassen｜企業財務管理者｜prepared remarks, Q&A
- Analyst A, Firm X｜法人 / 分析師｜Q&A

### 發言者逐一拆解
#### Roger Dassen｜企業財務管理者
- 主題索引：Q1 guidance、FY guidance、gross margin、cash return
- 現在 x 商機：...
- 現在 x 風險：...
- 短期（未來）x 商機：...
- 短期（未來）x 風險：...
- 長期（未來）x 商機：...
- 長期（未來）x 風險：...
- 背景事實 / 口徑 / 市場知識索引：...

### 法人提問 vs 公司回答對照
- 主題：AI demand visibility
  - 法人提問：...
  - 公司回答：...
  - 一致性：部分一致
```

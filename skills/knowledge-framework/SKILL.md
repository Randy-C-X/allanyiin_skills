---
name: knowledge-framework
description: 當使用者要把一段文字、議題、提案、需求、策略草稿或問題描述套用到合適的知識框架時使用。適合「幫我找最適合的框架」「用 SWOT/SCQA/SMART/5W2H 改寫這段」「幫我把內容套進知識框架」這類請求；會先比對 `references/framework-catalog.tsv` 與 `references/framework-selection-guide.md`，挑出 1-3 個真正相關的框架，先列出框架名稱、定義與適用理由，再依框架重寫內容。若選到 SWOT，必須一併納入 TOWS；若沒有合理可套用的框架，直接回覆「無可套用之框架」。不適用於硬湊框架、純自由發揮改寫，或需要查最新事實後才能判斷的研究任務。
version: 2026.3.31
homepage: https://github.com/AllanYiin/skills/tree/main/skills/knowledge-framework
license: MIT
metadata: {"author":"Allan Yiin","language":"zh-TW","category":"analysis","short-description":"比對知識框架後說明理由並依框架改寫內容，SWOT 必帶 TOWS"}
---

# Knowledge Framework

## Purpose

把使用者輸入的文字或想法，對應到最合適的知識框架，而不是先假設任何框架都能硬套。
此 skill 會先從知識庫找出 1-3 個合理且有意義的候選框架，說明每個框架的定義與適用理由，再依框架重組與改寫內容；若沒有合理匹配，直接明確回覆「無可套用之框架」。

## Scope

### In scope
- 依輸入內容比對知識框架，選出 1-3 個真正相關的框架。
- 在改寫前先列出「框架名稱、定義、選用理由」。
- 依框架重組原文結構，讓內容更清楚、更可執行或更便於分析。
- 根據內容類型選擇策略、問題分析、目標設定、溝通、專案、流程或決策類框架。
- 若選到 `SWOT`，一律連同 `TOWS` 一起納入。
- 若環境支援 canvas，優先在 canvas 內撰寫與編修；若環境不支援，則在當前工作區或回覆中完成。

### Out of scope
- 為了看起來專業而硬套不相關的框架。
- 把框架名稱當成裝飾詞，卻不真的依框架邏輯重組內容。
- 需要先查證最新市場、法規、公司或產品事實才可判斷的研究任務。
- 單純自由潤稿、文案自然化或長文風格改寫但沒有框架需求的任務。
- 假裝任何輸入都一定能套框架；不適合時必須直接說明無法套用。

## Primary use cases (2-3)

1) **把商業或策略草稿套進分析框架**
- Trigger examples: "幫我看看這段策略討論適合什麼框架。", "用 SWOT 幫我整理這個新產品計畫。"
- Expected result: 挑出像 `SWOT + TOWS`、`PESTLE`、`VMOST` 這類相關框架，先說明理由，再把內容改寫成框架化版本。

2) **把問題描述改成結構化分析**
- Trigger examples: "這段需求很亂，幫我找知識框架整理。", "把這個問題陳述套到 5W2H 或其他適合框架。"
- Expected result: 根據問題性質挑 `5W2H`、`IDEAL`、`SCORE`、`PDCA`、`FMEA` 等框架，整理出更清楚的分析結構。

3) **把提案或簡報內容改成有說服力的結構**
- Trigger examples: "這段簡報開場可以套什麼框架？", "幫我用 SCQA 改寫這段提案。"
- Expected result: 選出像 `SCQA`、`AIDA`、`GROW` 或其他真正適合的框架，先說明適配原因，再輸出重寫結果。

## Workflow overview

1. 先讀使用者輸入、附檔與現有對話，判斷要整理的是什麼類型的內容。
2. 依 `references/framework-catalog.tsv` 與 `references/framework-selection-guide.md` 篩出 1-3 個合理候選框架。
3. 若沒有框架真能合理套用，直接回覆「無可套用之框架」。
4. 若有候選框架，先列出框架名稱、定義與選用理由。
5. 若候選含 `SWOT`，自動把 `TOWS` 納入，並在改寫時把策略配對一起做完。
6. 依框架重組與改寫內容，保留原意與關鍵事實，不擅自延伸不相干段落。
7. 依 `references/output-contract.md` 做最後檢查，確認回覆順序、措辭與 fallback 都正確。

## Communication notes

- User vocabulary: 知識框架、套框架、分析模型、幫我比對、幫我整理、改寫、重構、SWOT、TOWS、SCQA、SMART、5W2H。
- Avoid jargon: 把 `internal/external factors` 說成「內部因素 / 外部因素」，把 `fit` 說成「適配程度」，把 `narrative structure` 說成「敘事結構」。
- Least-surprise rule: 使用者期待的是「先說明為什麼選這個框架，再真的套用它」，不是只丟框架名詞，也不是把原文隨便改寫成漂亮格式。

## Routing boundaries

- Neighboring skills / workflows:
  - `spec-organizer`: 任務核心是整理成技術或產品規格，不是套知識框架時，應交棒。
  - `slide-content-planner`: 任務核心是整份簡報逐頁規劃時，應交棒。
  - `alternative-solution-designer`: 任務核心是提出多條替代方案與取捨，不是框架套用時，應交棒。
  - `longform-writing-process`: 任務核心是長文策劃、多人評審或多輪改稿時，應交棒。
- Negative triggers:
  - "幫我自由發揮改得更順就好"
  - "幫我查最新產業趨勢再決定框架"
  - "我只要翻譯，不要分析"
  - "每個段落都硬塞一個框架"
- Handoff rule: 一旦任務主軸從「選框架並套用」轉成「查資料」「做完整 spec」「做投影片大綱」或「純文風潤稿」，就停止擴張本 skill 範圍並交給相鄰技能。

## Language coverage

- Primary language(s): 繁體中文，次要支援英文框架名稱與中英混寫輸入。
- Mixed-language trigger phrases: framework、SWOT、TOWS、SCQA、SMART、rewrite、apply framework、problem framing、strategy analysis。
- Locale-specific wording risks:
  - 中文回覆優先保留繁中語感，不要硬套簡中商管術語。
  - 框架英文縮寫可保留，但第一次出現應補中文說明。
  - 遇到 `PESTEL` / `PESTLE`、`5W1H` / `5W2H` / `5W3H` 這類變體時，需明確指出採用哪個版本。

## Success criteria

### Quantitative (targets)
- Trigger accuracy: 至少 90% 的明顯知識框架套用需求能命中。
- Tool calls: 一般案例 0-2 次；只有讀取附檔或知識庫時才增加。
- Failures: 100% 遵守 `SWOT` 必帶 `TOWS`；100% 在無適配框架時回覆精確 fallback。

### Qualitative
- 不過度牽強，不把所有輸入都塞進框架。
- 先解釋框架，再改寫內容，輸出順序穩定。
- 改寫後看得出框架真的有被使用，而不是只換標題。

## Instructions

### Step 0: Confirm inputs
- Read the existing conversation/files first; ask follow-up questions only when a wrong assumption would materially change the outcome.
- 若當前介面支援 canvas 且尚未啟動，先在 canvas 內撰寫與編修；若此環境不支援 canvas 控制，直接在當前工作區或回覆中完成，並只需簡短說明一次。
- 至少確認以下資訊：
  - 使用者提供的是原文、主題、問題陳述，還是想新增到知識框架中的零散內容
  - 使用者想要的是分析、提案、策略、目標、流程、溝通，還是專案管理
  - 是否已有指定框架；若有，仍要檢查是否真的適合

### Step 1: Identify the real structure need
- 先判斷輸入的主要任務型態，不要先看哪個框架名字比較有名。
- 優先辨識這些訊號：
  - 在做內外部局勢盤點：考慮 `SWOT`、`TOWS`、`PEST`、`PESTLE`
  - 在做說服或提案敘事：考慮 `SCQA`、`AIDA`
  - 在做目標設計：考慮 `SMART`、`OKR`、`CLEAR`、`FAST`
  - 在做問題拆解：考慮 `5W1H`、`5W2H`、`5W3H`、`IDEAL`、`SCORE`
  - 在做流程或品質改善：考慮 `PDCA`、`DMAIC`、`SIPOC`、`FMEA`
  - 在做角色或決策分工：考慮 `RACI`、`DACI`、`RAPID`
  - 在做策略展開：考慮 `VMOST`、`SOAR`、`STP`
- 若輸入只是資訊極少的單句感想，且無法支撐合理框架化，準備走 fallback。

### Step 2: Shortlist only meaningful frameworks
- 以 `references/framework-selection-guide.md` 為主，從知識庫挑出 1-3 個最合適的框架。
- 選框架時必須同時滿足：
  - 能真實改善原文的結構或分析深度
  - 和內容類型有直接對應
  - 多個框架若同時選用，彼此順序合理
- 不可因為使用者提到某框架名稱就無條件套用；若指定框架不合適，應直接指出並改提更合適的框架。
- 若選到 `SWOT`，一定同步加入 `TOWS`，因為 `SWOT` 只做盤點，`TOWS` 才把盤點結果轉成策略組合。

### Step 3: Explain frameworks before rewriting
- 先列出即將套用的框架，不可直接跳去改寫。
- 每個框架至少要說明：
  - 框架名稱
  - 核心定義
  - 為什麼它適合這份內容
- 若包含 `SWOT`，還要補一句 `TOWS` 的角色：它是把優劣勢與機會威脅交叉配對，生成對應策略。

### Step 4: Rewrite by framework, not by decoration
- 依選定框架重組內容，不只是把原文拆到幾個標題底下。
- 若多個框架並用，採能形成合理流程的順序，例如：
  - `PESTLE -> SWOT -> TOWS`
  - `SCQA -> SMART`
  - `5W2H -> RACI`
- 保留原文事實與關鍵限制；若框架需要補全缺漏，應明示哪些是推論，不可偷渡新事實。
- 若使用者只要求套用在某段落，就只改那段，不擅自全面重寫。

### Step 5: Fallback rule
- 若沒有任何框架能合理套用，直接回覆：
  - `無可套用之框架`
- 不要補多餘安慰句，不要硬給泛泛建議，不要勉強塞入最接近但其實不適合的框架。

### Step 6: Finalization and QA
- 依 `references/output-contract.md` 檢查輸出順序是否為「框架清單與理由 -> 套用後改寫」。
- 檢查是否過度牽強、是否遺漏 `SWOT -> TOWS` 規則、是否誤把自由潤稿當成框架任務。
- Run `python ..\\skill-creator-advanced\\scripts\\format_check.py .`
- Run `python ..\\skill-creator-advanced\\scripts\\quick_validate.py .`
- Validate outputs against the checklist in `references/quality_checklist.md`

## Testing plan

### Triggering tests
- Should trigger:
  - "請根據這段內容找最適合的知識框架並改寫。"
  - "幫我看看這段商業想法適合套 SWOT 還是別的框架。"
  - "把這份提案先比對知識框架，再挑最合理的套用。"
  - "我有一段問題描述，幫我用 5W2H 或其他合適框架重構。"
  - "用 SCQA 幫我整理這段簡報開場，如果不適合請換框架。"
- Should NOT trigger:
  - "幫我把這段文字改自然一點。"
  - "幫我查 2026 年最新電商市場數據。"
  - "幫我把這份需求整理成 PRD。"
  - "幫我做完整簡報逐頁大綱。"
  - "幫我逐句翻譯成英文。"
- Near-miss / confusing cases:
  - 使用者點名 `SWOT`，但輸入其實只是單段簡報敘事，`SCQA` 更適合。
  - 使用者想要「架構化」，但其實是要 `spec-organizer` 的規格化輸出。
  - 使用者給的內容太稀薄，任何框架都只能變成空泛模板。

### Functional tests
- Test case: 策略草稿套用 `SWOT + TOWS`
  - Given: 一段描述新產品上市機會、內部能力與外部競爭壓力的草稿
  - When: 啟動本 skill
  - Then:
    - 先列 `SWOT` 與 `TOWS` 定義與理由
    - 先做四象限盤點，再補策略配對
    - 不可只做 `SWOT` 而漏掉 `TOWS`

- Test case: 問題描述套用 `5W2H`
  - Given: 一段含場景、問題、影響與資源限制的需求描述
  - When: 啟動本 skill
  - Then:
    - 輸出明確的 `What / Why / Where / When / Who / How / How much`
    - 補齊不清楚之處時要標示為推論或待確認

- Test case: 提案段落套用 `SCQA`
  - Given: 一段簡報前言，內容含現況、痛點與想推方案
  - When: 啟動本 skill
  - Then:
    - 先說明 `SCQA` 為何比 `SWOT` 更適合
    - 改寫結果要有 Situation、Complication、Question、Answer 的邏輯

- Test case: 無法合理套用框架
  - Given: 一句沒有上下文的零散感想
  - When: 啟動本 skill
  - Then:
    - 直接回覆 `無可套用之框架`
    - 不硬湊框架

### Performance comparison (optional)
- Baseline (no skill): 常見失敗是只回一個流行框架名詞、沒有理由、沒有改寫，或把任何內容都硬塞進 `SWOT`。
- With skill: 先比對知識庫、限制候選框架數、強制先解釋再改寫，並用 fallback 阻止過度牽強。

### ROI guardrail
- Quality gain must justify extra:
  - Time: 多花的時間必須換到更正確的框架選擇，而不是更長的空話。
  - Tokens: 不接受長篇框架百科；只保留跟當前內容直接相關的定義與理由。
  - Maintenance burden: 新增框架或調整邊界時，優先更新 `references/framework-catalog.tsv` 與 `references/framework-selection-guide.md`，不要把知識散落在 SKILL.md。

### Regression gates
- Minimum pass-rate delta: `+0.08`
- Maximum allowed time increase: `20s`
- Maximum allowed token increase: `3500`
- Maximum under-trigger failures: `1 / eval batch`
- Maximum over-trigger failures: `1 / eval batch`

### Feedback loop
- Common failure signals:
  - 明明不適合還硬套框架
  - 只列框架名稱，沒有定義與理由
  - 選了 `SWOT` 卻沒補 `TOWS`
  - 套完框架後只是改標題，內容結構沒變
  - 遇到資訊太少時沒有走 fallback
- Likely fix:
  - 收緊 `description` 的觸發情境與 negative triggers
  - 擴寫 `references/framework-selection-guide.md` 的選用條件與 near-miss
  - 補強 `references/output-contract.md` 與 `references/trigger-evals.json`

## Eval workflow

- Save approved prompts to `assets/evals/evals.json`
- Define release thresholds in `assets/evals/regression_gates.json`
- Prepare paired runs with the repo-level eval workspace toolchain
- If the environment supports subagents or parallel workers, launch with-skill and baseline runs in the same batch
- After runs complete, aggregate results and generate a review viewer
- Validate release thresholds with the repo-level regression-gate checker against `assets/evals/regression_gates.json`

## Distribution notes

- Packaging: 使用 repo-level 的 packaging toolchain 從 skill folder 外打包，不要把打包腳本寫成此 skill 內相對路徑。
- Repo-level README belongs *outside* this skill folder.

## Troubleshooting

- Symptom: 回覆看起來像框架名詞清單，不像真正套用。
  - Cause: 只做名詞匹配，沒有依框架重組內容。
  - Fix: 回到 Step 4，要求每個段落都對應到框架的實際欄位或邏輯順序。

- Symptom: `SWOT` 被用了，但沒有任何策略推導。
  - Cause: 忘了 `TOWS` 是強制搭配規則。
  - Fix: 重新輸出 `SWOT + TOWS`，補上 `SO / ST / WO / WT` 類型的策略配對。

- Symptom: 使用者只給一句模糊話，卻仍硬套框架。
  - Cause: 沒有遵守 fallback rule。
  - Fix: 直接回覆 `無可套用之框架`，不要拿最相近框架硬補。

- Symptom: 任務其實是查資料或做 spec，卻被本 skill 攔走。
  - Cause: 邊界定義太寬。
  - Fix: 依 `Routing boundaries` 交棒給研究、spec 或簡報相關 skill。

## Resources

- `references/framework-catalog.tsv`
- `references/framework-selection-guide.md`
- `references/output-contract.md`
- `references/quality_checklist.md`
- `references/trigger-evals.json`
- `assets/evals/evals.json`
- `assets/evals/regression_gates.json`

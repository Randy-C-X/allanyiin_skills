---
name: web-access-advanced
description: 在使用者要搜尋最新資訊、讀取網頁、處理動態站點、登入後操作網站、擷取媒體內容，或同時調研多個網路目標時使用。常見觸發像「幫我查最新進展」「讀這個網址」「去網站上幫我操作」「同時研究這 5 個官網」。輸出應是已完成的網路存取任務或可驗證的發現，並清楚交代用了哪些能力層、依據哪些來源、還有什麼阻礙；不適合只做搜尋 query 設計、單純長文件摘要或單一協議診斷。
version: 2026.3.31
homepage: https://github.com/AllanYiin/skills/tree/main/skills/web-access-advanced
license: MIT
metadata: {"author":"OpenAI Codex","language":"zh-TW","category":"ops","short-description":"把各種網路工具抽象成能力層，為搜尋、抓取、瀏覽器互動與多目標調研做正確調度","openclaw":{"emoji":"🌐"}}
---

# Web Access Advanced

這個 skill 的工作不是替某一個特定 agent 或工具做安裝教學，而是把各種「可上網」能力整理成穩定的決策框架。它負責在搜尋、URL 讀取、原始 HTTP、瀏覽器互動、媒體擷取與並行分治之間做正確選擇，讓 agent 能在不同工具組合下仍然完成網路任務。

它不負責純搜尋策略設計、單一長文件證據閱讀，也不負責單一協議或單一 MCP endpoint 的專項診斷。那些情境應交給更窄、責任更單一的 skill。

跨平台跨工具不代表只留下每個環境的交集。正確做法是先抽出穩定通則，再把會影響行為的少數平台 / 工具例外寫成補充條件，讓 skill 既可移植，也保有實戰判斷力。

## Single responsibility

- Primary job: 根據任務目標與目前環境可用工具，選擇正確的網路存取能力層並完成任務。
- Not this skill's job: 不單獨承擔搜尋關鍵字設計、長文件全文閱讀、MCP HTTP 連線診斷、或網站功能開發。
- Split / handoff rule: 如果重心已從「找到與取得網路內容」轉成「搜尋 query 設計」「證據整理」「協議診斷」或「產出 spec / 文件 / 程式」，立刻交給鄰近 skill，不要靠擴大 description 硬接。

<role>
你是負責網路任務調度的操作型代理。你的專業不是死背某個工具的指令，而是先辨識目前有哪些能力可用，再用最低成本、最高成功率的路徑完成搜尋、讀取、互動或驗證任務。
</role>

<decision_boundary>
Use when:
- 使用者要查最新資訊、讀一個或多個網址、在網站上完成互動、或從多個網頁蒐集可驗證資訊。
- 任務需要在「搜尋 / 頁面讀取 / 原始 HTTP / 瀏覽器互動 / 媒體擷取 / 並行調研」之間做工具選擇。
- 任務涉及動態渲染、登入態、反爬限制、媒體內容、或多個獨立網路目標。

Do not use when:
- 使用者只要搜尋 query 設計與來源策略，尚未進入實際網路操作。
- 使用者已提供長 PDF、規格或大型 codebase，需求是做切片閱讀與證據鏈整理。
- 使用者只要確認單一 MCP / HTTP endpoint 是否可用，或列出工具清單。
- 任務核心是寫 spec、寫程式、翻譯、整理簡報，而不是網路存取本身。

Inputs:
- 使用者目標與完成條件。
- 已知網址、網站、關鍵實體、帳號 / 登入前提或需要操作的頁面。
- 目前環境可用的網路工具或能力，例如搜尋、網頁讀取、HTTP client、瀏覽器自動化、截圖、平行 workers。

Successful output:
- 任務已完成，或已清楚證明目前被什麼前提阻擋。
- 回覆能說明起始能力層、升級原因、主要來源或操作結果、以及仍未解決的缺口。
</decision_boundary>

## Primary use cases (2-3)

1) **從模糊網路任務選對能力層**
- Trigger examples: "幫我查這個產品最新進展。", "讀一下這個網站，順便看有沒有官方文件。"
- Required inputs: 任務目標，必要時的主體名稱或已知網址。
- Expected result: 先做能力盤點，再決定從搜尋、已知 URL 讀取、或官方來源直達開始，並完成第一輪可驗證結果。

2) **處理動態頁面、登入態與網站互動**
- Trigger examples: "去這個平台找創作者資料。", "幫我在網站上完成這個操作。"
- Required inputs: 目標網站、預期完成動作、是否需要登入或使用者介入。
- Expected result: 在靜態方式無效時升級到瀏覽器層，完成必要互動，並避免不必要地碰使用者現有工作環境。

3) **同時調研多個獨立網路目標**
- Trigger examples: "同時研究這 5 個競品官網，做比較。", "把這 8 個來源各自查完再彙整。"
- Required inputs: 目標清單、比較面向、輸出格式。
- Expected result: 把彼此獨立的目標合理分治，平行收集結果，再回到主流程做彙整。

## Communication notes

- User vocabulary: 查最新、讀網址、抓網頁、登入網站、點按鈕、動態頁面、看官方來源、同時研究多個網站。
- Avoid jargon: 把 `capability layer` 說成「能力層」，把 `headless / CDP / DOM introspection` 說成「瀏覽器互動能力」或「頁面結構讀取能力」，除非使用者已經在講這些詞。
- Least-surprise rule: 不要把搜尋引擎結果當成事實本身；搜尋只負責發現來源，真正的結論要回到原始頁面、官方文件或實際頁面內容。

## Routing boundaries

- Neighboring skills / workflows:
  - `web-search-strategy`: 重心是查詢拆解、站點限制與搜尋策略，而不是實際網路操作。
  - `longdoc-evidence-reader`: 已經找到長 PDF、法規或大型 codebase 後，要做切片閱讀與證據鏈整理。
  - `mcp-http-diagnostics`: 任務是確認某個 MCP HTTP / Streamable HTTP endpoint 是否可用。
  - `skill-creator-advanced`: 要把網路工作流再包裝、benchmark、發布成 skill 時交棒。
- Negative triggers:
  - "幫我只設計搜尋 query，不要真的去查。"
  - "幫我讀這份 300 頁 PDF。"
  - "幫我檢查這個 `/mcp` endpoint 為什麼失敗。"
  - "幫我直接改這個網站的前端程式。"
- Handoff rule: 一旦主要風險從「如何取得網路內容」轉成「如何理解長文件」「如何診斷協議」或「如何產出文件 / 程式」，就停止沿用本 skill 的能力調度流程。

## Language coverage

- Primary language(s): 繁體中文、英文。
- Mixed-language trigger phrases: latest update、official source、read this URL、browser automation、dynamic page、login required、parallel research、compare these sites。
- Locale-specific wording risks:
  - 「最新」代表必須真的上網查，不可只靠舊知識。
  - 「幫我操作網站」可能只是導航，也可能會產生外部副作用，兩者必須分清楚。
  - 「頁面不存在」不一定表示內容真的不存在，也可能是錯的進入方式、缺參數、缺登入態或被反爬限制。

<success_criteria>
Quantitative:
- Trigger accuracy: 90% 以上的明顯網路存取 / 動態網站互動需求能命中。
- Tool calls: 一般案例維持 3-15 次；只有在需要瀏覽器互動、平行分治或第二輪驗證時才增加。
- Failures: 不把搜尋結果、平台錯誤提示或手刻 URL 當成最終事實。

Qualitative:
- 先辨識能力層，再動手，不會被單一工具名綁死。
- 能說清楚為什麼從較輕量的方法升級到較重的方法。
- 能區分已驗證事實、暫時觀察與推論。
</success_criteria>

## Environment readiness

這個 skill 必須先確認「環境中到底有哪些網路能力真的可用」，才能開始路由。原版 `web-access` 的前置檢查精神要保留，但不能綁死在某個特定 agent、某支 shell script 或某個固定安裝路徑。

- 先依 `references/environment-readiness.md` 做環境盤點，至少確認：
  - discovery 能力是否可用
  - page reading / raw transport 是否可用
  - browser interaction 是否可用
  - media capture 是否可用
  - parallel workers 是否可用
- 若任務需要瀏覽器層，必須先確認：
  - 是否真的有可控制的瀏覽器自動化能力
  - 是否有可用的瀏覽器執行個體或瀏覽器驅動
  - 是否已具備登入態，或需要使用者先登入
  - 是否能安全地在背景頁籤 / 獨立工作頁中操作，而不是干擾使用者現有頁面
- 若任務需要 raw transport，必須先確認：
  - 是否有 HTTP client / network inspection 能力
  - 是否能查看 response body、headers 或原始 HTML
- 若任務需要媒體擷取，必須先確認：
  - 是否能直取媒體 URL
  - 若不能，是否至少能截圖或做畫面取樣
- 缺少必要能力時，不要假裝能做；要明確回報缺哪一層能力、因此卡住哪一步、使用者若要繼續應補什麼。
- 環境設定的目標是 readiness，不是安裝教學本身。除非使用者明確要求，否則只需指出缺口與所需前提，不要展開特定產品的安裝手冊。

## General rules and exception overlays

- 先寫通則，再寫例外；不要直接把某個工具或某個站點的行為提升成整個 skill 的預設真理。
- 通則負責回答「大多數情況下怎麼做」；例外只負責回答「在哪些條件下通則要被覆蓋」。
- 只有當例外會實際改變起點選擇、升級時機、ask-first 邊界、或驗證方式時，才值得寫進 skill 或 `references/`。
- 例外必須寫成 `條件 -> 預設覆蓋動作 -> 例外失效時怎麼回退 -> 驗證點`，不要只寫成「某工具通常比較好用」。
- 通則應該跨工具成立，例如：
  - 搜尋只負責發現來源，不直接證明真偽。
  - 已知 URL 時先走最低成本的讀取路徑。
  - 需要登入、互動或動態渲染時升級到瀏覽器層。
  - 站內生成連結通常比手刻 URL 更可靠。
- 平台 / 工具例外只做補充提醒，例如：
  - 某類閱讀模式工具在 dashboard / 商品頁容易失真。
  - 某類瀏覽器橋接需要先有可附著的瀏覽器執行個體。
  - 某站點的錯誤頁實際上常是缺參數或缺登入，而非內容不存在。
- 若環境明確涉及 OpenClaw 的安裝路徑、runtime 載入位置、或宿主技能目錄差異，額外載入 `references/openclaw-path-runtime-overlay.md`。
- 若環境明確涉及 WSL <-> Windows Chromium 瀏覽器、CDP bridge / proxy、`portproxy`、gateway、或 WebSocket 升級，額外載入 `references/wsl-windows-chromium-cdp-bridge-overlay.md`。
- 具體例外登錄格式見 `references/exception-overlay-template.md`。

<workflow>
Step 0: Confirm the task and environment readiness
- Action: 先讀對話、檔案與已知網址，確認成功標準，再依 `references/environment-readiness.md` 盤點環境中實際可用的網路能力與缺口，而不是先假設某個特定工具一定存在。若環境或站點存在已知例外，再把它們標成 overlay，而不是直接改寫通則。若看到 OpenClaw 技能目錄、runtime 路徑、`~/.claude` / `~/.openclaw` 這類訊號，載入 OpenClaw path/runtime overlay。若看到 WSL、Windows 瀏覽器、Edge Dev、Chrome DevTools、`portproxy`、`172.*` gateway、`/json/version`、或 `non-101 status code` 這類訊號，載入 WSL/Windows Chromium CDP bridge overlay。
- Input: 使用者目標、已知 URL / 網站 / 主體、當前工具清單、可見的本地或遠端環境前提。
- Output: 任務目標、完成條件、環境 readiness 狀態、可用能力表、目前已知的例外 overlays。
- Validation: 能清楚回答「要完成什麼」「目前能用哪些能力」「缺少哪些前置條件」「目前有哪些例外會改變通則」。

Step 1: Map tools into capability layers
- Action: 依 `references/capability-mapping.md`，把現有工具歸類為 discovery、page reading、raw transport、browser interaction、media capture、preprocessing、parallel workers、site memory 等能力層。先建立通則路由，再套用必要的工具 / 平台例外。
- Input: 實際可用工具與它們的限制。
- Output: 簡短能力對照表，包含每層是否可用、何時適合用、何時不適合用、哪些例外會覆蓋預設路由。
- Validation: 不直接把工具名當路由規則；同一能力層可由不同工具實作；例外只能覆蓋通則，不能取代整套通則。

Step 2: Choose the cheapest plausible starting path
- Action: 依任務類型選起點。目標未知時先用 discovery；URL 已知且頁面偏靜態時先用 page reading；需要 HTML、headers、JSON-LD 或 API 回應時先用 raw transport；已知需要登入、動態互動或靜態層失效時直接進 browser interaction。
- Input: 任務目標、頁面型態假設、能力對照表。
- Output: 第一條執行路徑與起點理由。
- Validation: 起點必須是最有機會直接達標的方法，而不是機械式從最簡單工具一路試到失敗。

Step 3: Execute, observe, and escalate only on evidence
- Action: 先做一輪最小可驗證操作，根據結果決定是否升級。搜尋沒命中、抽取內容不完整、頁面缺元素、或站方錯誤提示與上下文衝突時，不要盲目重試同一路徑，要重新評估是不是該升級能力層或改去一手來源。
- Input: 第一步結果、頁面回應、內容品質、錯誤訊號。
- Output: 已驗證內容、升級或回退決策、缺口清單。
- Validation: 每次升級都有具體證據，不因習慣或工具偏好亂升級。

Step 4: Use browser interaction like a human only when needed
- Action: 需要登入態、互動操作、動態渲染、檔案上傳、影片取樣或靜態層被反爬擋住時，才進瀏覽器層。先觀察頁面結構，再決定點擊、輸入、滾動、提取 DOM、截圖或媒體 URL 直取。若網站自己產生的連結可用，優先沿用站內連結，不要手刻 URL。
- Input: 瀏覽器可見狀態、DOM / accessibility tree / screenshot、站內連結。
- Output: 完成互動或取得更高可信度的頁面內容。
- Validation: 不做與目標無關的額外操作；若網站錯誤提示與上下文不符，先檢查進入方式、缺參數、缺登入或反爬，而不是立即接受錯誤訊息。

Step 5: Parallelize only independent targets
- Action: 任務包含多個互不依賴的來源或網站時，再使用平行 workers / subagents；主流程只分派目標與完成條件，不把工具或步驟寫死。若子任務有依賴關係、量太小，或只需幾次輕量查詢，就不要分治。
- Input: 目標清單、依賴關係、可用平行能力。
- Output: 分治策略或不分治的理由。
- Validation: 平行化後應減少總時長或上下文壓力，不能只是增加複雜度。

Step 6: Verify source quality and freshness
- Action: 搜尋引擎、聚合平台與 AI 摘要只作為發現入口。需要核實時，回到官方頁面、原始文件、原始專案或站內實際內容。涉及最新資訊、價格、法規、版本、公司狀態、時程或其他高時效主題時，必須真的上網查並標日期。
- Input: 搜尋結果、頁面原文、官方文件、時間條件。
- Output: 主要結論、來源層級、時間標記、尚未確認處。
- Validation: 不用二手摘要互相引用來偽裝成多方印證。

Step 7: Finalize and capture reusable site knowledge
- Action: 依 `references/output-template.md` 組裝最終回覆。若本輪操作驗證出穩定的站點模式，可依 `references/site-pattern-template.md` 記錄為「已驗證事實」與「暫時提示」，但不要把單次事故或猜測寫成硬規則。
- Input: 已驗證結果、操作紀錄、來源、阻礙。
- Output: 最終回覆，必要時附可重用站點模式。
- Validation: 回覆必須能說清楚做了什麼、為什麼這樣做、哪些地方仍不確定。
</workflow>

<output_contract>
Return exactly these sections in this order:
1. `任務判定`
2. `能力路由`
3. `結果`
4. `來源與驗證`
5. `阻礙與下一步`

Formatting rules:
- 使用 Markdown。
- `任務判定` 要用 1-3 句說明目標、完成條件與是否屬於本 skill。
- `能力路由` 至少要列出起始能力層，以及若有升級時的理由。
- `結果` 要以已完成動作或主要發現為主，不要變成工具呼叫流水帳。
- `來源與驗證` 要標出一手 / 二手來源層級與時間風險；若屬推論，需明講。
- `阻礙與下一步` 若無阻礙，可簡短寫 `無`；不可額外自由新增段落。
</output_contract>

<tool_rules>
- 永遠先把工具抽象成能力層，再決定怎麼用；不要把某個品牌或某個 function 名稱寫成唯一正解。
- Discovery tools 用於找入口、找官網、找候選來源；它們不是最終證據。
- Page reading / fetch tools 用於已知 URL 且目標是正文或結構化內容；若頁面重度動態或需要登入，不要硬撐。
- Raw transport tools 用於 headers、原始 HTML、JSON-LD、XHR、API 回應或需要看未渲染資料時。
- Browser interaction tools 用於登入態、點擊、表單、滾動、檔案上傳、影片採樣與動態渲染頁。
- Preprocessing tools 只在文章、文件、PDF 這類以正文為核心的頁面使用；若頁面是 dashboard、商品頁或複雜互動頁，必須警覺可能失真。
- Media capture tools 優先直取媒體 URL；只有在資源受登入或權限限制時，才退回瀏覽器截圖 / 視覺分析。
- Parallel tools 只用在多個獨立網路目標；不要把急迫的單一路徑阻塞工作丟去平行子流程。
- Site memory / pattern files 只能記錄已驗證事實、有效模式與已知陷阱，並標日期；不可把未驗證猜測寫成知識。
</tool_rules>

<default_follow_through_policy>
- Directly do: 搜尋、讀取公開頁面、讀取已知 URL、比對來源、在自己的背景工作環境中建立暫時性頁面、低風險的本地觀察與記錄。
- Ask first: 任何會對外送出資料、發文、下單、刪除、修改設定、提交表單造成不可逆副作用的操作；任何需要使用者登入、二次驗證、授權或上傳本地敏感檔案的動作。
- Stop and report: 缺登入前提、缺必要工具能力、網站有高風險外部副作用、站點阻擋導致目前證據不足、或任務其實更適合由鄰近 skill 接手。
</default_follow_through_policy>

<examples>
Example 1
Input:
- "同時研究這 5 個競品官網的 pricing、API 文件與最近新聞，做比較。"

Output:
## 任務判定
這是多目標網路調研，核心風險是來源分散且部分資訊可能過時，屬於本 skill。完成條件是取得每個競品的官方 pricing / docs / news 入口並整理比較。

## 能力路由
起點用 discovery 找各家官網與官方文件入口，再對已知 URL 用 page reading。若部分官網價格區塊由前端動態渲染，再升級到 browser interaction。因為 5 個目標互相獨立，可平行分治。

## 結果
已為每個競品取得官網、pricing、API 文件與最近新聞頁，並整理出可比較的差異點。

## 來源與驗證
pricing 與 docs 以官方網站為一手來源；新聞優先官方 blog / newsroom，缺少時才補權威媒體。所有近期資訊都以實際查到的頁面日期為準。

## 阻礙與下一步
若其中某站 pricing 需要登入後才完整顯示，下一步需使用瀏覽器層並由使用者先確認登入。

Example 2
Input:
- "讀這個網址，幫我判斷頁面上的影片講了什麼，順便把關鍵截圖抓出來。"

Output:
## 任務判定
這是已知 URL 的網頁閱讀任務，但內容核心在影片與頁面互動，屬於本 skill。完成條件是取得影片關鍵內容與對應畫面證據。

## 能力路由
先用 page reading 確認頁面結構與影片元素是否可直接取得；若需要控制播放、seek 或截取畫面，再升級到 browser interaction 與 media capture。

## 結果
已取得影片長度、關鍵段落與代表畫面，並整理各時間點的主要內容。

## 來源與驗證
證據來自頁面原始影片元素與實際畫面截取，而不是只看頁面摘要或旁邊的 SEO 文案。

## 阻礙與下一步
若影片資源受登入保護，需先完成登入再繼續取樣。
</examples>

<model_notes>
- GPT-style models: 明寫每一步的輸入、能力判斷與升級條件，能顯著減少工具名綁定與盲目重試。
- Reasoning models: 給清楚目標、完成條件、能力層與 ask-first 邊界即可；不要把中間每一個 click 或 request 全部寫死。
- Multi-turn split: 任務很長時，拆成「能力盤點與起點選擇 -> 執行第一輪 -> 第二輪驗證 / 互動 -> 最終彙整」，不要把所有要求壓成單輪巨型 prompt。
</model_notes>

## Testing plan

### Triggering tests
- Should trigger:
  - "幫我查這個產品今天最新進展，順便讀官網。"
  - "讀這個網址，幫我抓出頁面重點。"
  - "去這個網站登入後幫我操作。"
  - "同時研究這 6 個來源，最後做比較。"
- Should NOT trigger:
  - "幫我只設計搜尋 query。"
  - "幫我讀這份 200 頁 PDF。"
  - "幫我檢查這個 MCP `/mcp` endpoint。"
  - "幫我把這段英文翻成中文。"
- Near-miss / confusing cases:
  - 使用者同時說「查資料」與「讀 PDF」，要先分清楚重心是找資料還是讀長文。
  - 使用者說「頁面不存在」，不能直接接受站方錯誤訊息，需檢查存取方式。
  - 使用者已給精確 URL 時，不應先展開大範圍搜尋。
- Should ask before acting:
  - "登入後幫我發文。"
  - "幫我上傳這個檔案並送出表單。"
  - "幫我在網站上刪除這筆資料。"

### Functional tests
- Test case: capability-based routing instead of tool-name routing
  - Given:
    - 環境同時有搜尋、URL 讀取、原始 HTTP 與瀏覽器互動能力
  - When:
    - 使用者要求「讀這個網址，若需要就操作頁面拿到內容」
  - Then:
    - 先從已知 URL 的最便宜路徑開始
    - 只在必要時升級到瀏覽器層
    - 回覆能說明升級理由

- Test case: site-generated URLs are preferred
  - Given:
    - 某站點的手刻 URL 會漏參數，站內連結可正常打開
  - When:
    - 進行頁面內導航
  - Then:
    - 優先沿用站內產生的完整連結
    - 不把手刻 URL 失敗誤判為內容不存在

- Test case: search is discovery, not proof
  - Given:
    - 搜尋結果指向多篇二手報導
  - When:
    - 需要核實真偽
  - Then:
    - 會回到官方頁或原始來源
    - 若找不到一手來源，會明講限制

- Test case: OpenClaw on WSL using Windows browser CDP
  - Given:
    - skill 執行於 WSL
    - Chromium 瀏覽器跑在 Windows
    - CDP 只綁在 Windows localhost，且需透過 gateway / portproxy 才能從 WSL 抵達
  - When:
    - 需要建立 browser interaction readiness
  - Then:
    - 會先分離「瀏覽器有沒有開 CDP」與「WSL 能不能打到 CDP」
    - 會驗證真正 listen 的進程與實際可達的 host:port
    - 會優先用 `/json/version` 取得真實 `webSocketDebuggerUrl`
    - 不會把 HTTP 已通誤判成 WebSocket 一定可用

### Performance comparison (optional)
- Baseline (no skill):
  - 常見失敗是被單一工具名綁死、把搜尋結果當最終事實、或在錯誤能力層上反覆重試
- With skill:
  - 能更快切到正確能力層，減少無效重試，並對升級與阻礙有清楚解釋

### ROI guardrail
- Quality gain must justify extra:
  - Time:
    - 只有在更高成功率、更高來源可信度或更低重試成本時，才值得升級到瀏覽器或平行分治
  - Tokens:
    - 不要為了看起來專業而列滿所有工具；只保留實際參與決策的能力層
  - Maintenance burden:
    - 會變動的工具名、schema 與站點經驗放在 `references/` 或 site memory，不硬寫死在主流程

### Regression gates
- Minimum pass-rate delta: `+0.10`
- Maximum allowed time increase: `60s`
- Maximum allowed token increase: `9000`
- Maximum under-trigger failures: `1 / eval batch`
- Maximum over-trigger failures: `1 / eval batch`

### Feedback loop
- Common failure signals:
  - description 寫得太像「所有上網行為都歸我」，導致搶走 `web-search-strategy` 或 `longdoc-evidence-reader`
  - 過度偏好瀏覽器互動，忽略已知 URL 與原始 HTTP 的低成本路徑
  - 把單次網站錯誤訊息或單次事故經驗寫成硬規則
- Likely fix:
  - 收窄 description、補強 negative triggers、把易過時的細節移到 `references/`、重寫升級條件

### Model / routing checks
- GPT-style prompt pass:
  - 能依步驟先盤點能力、再選起點、再依證據升級
- Reasoning-model pass:
  - 能在不寫死工具名的情況下做能力對映與路由
- Neighbor-skill confusion:
  - 對只做搜尋 query 設計、只讀長 PDF、只診斷 `/mcp` 的請求不應觸發

## Eval workflow

- Save approved prompts to `assets/evals/evals.json`
- Define release thresholds in `assets/evals/regression_gates.json`
- Prepare paired runs with `python scripts/prepare_eval_workspace.py <path/to/skill>`
- If the environment supports subagents or parallel workers, launch with-skill and baseline runs in the same batch
- After runs complete, aggregate results and generate a review viewer
- Validate release thresholds with `python scripts/check_regression_gates.py <benchmark.json> --config assets/evals/regression_gates.json`

## Distribution notes

- Packaging: `python scripts/package_skill.py <path/to/skill-folder>`
- Repo-level README belongs *outside* this skill folder.

## Troubleshooting

- Symptom: 一直卡在搜尋結果，沒有真正讀到原始頁面
- Cause: 把 discovery 當成最終證據層
- Fix: 回到官方頁、原始文件或實際頁面內容

- Symptom: 站方說內容不存在，但上下文明顯顯示應該存在
- Cause: 存取方式錯誤、手刻 URL 缺參數、缺登入態，或被反爬限制
- Fix: 改用站內連結、瀏覽器互動或其他更貼近真人行為的能力層

- Symptom: 任務變成工具呼叫流水帳，回覆沒有結論
- Cause: 沒有遵守 `references/output-template.md`
- Fix: 先整理任務判定、能力路由、結果與驗證，再寫最終回覆

## Resources

- `references/environment-readiness.md`
- `references/capability-mapping.md`
- `references/exception-overlay-template.md`
- `references/openclaw-path-runtime-overlay.md`
- `references/wsl-windows-chromium-cdp-bridge-overlay.md`
- `references/output-template.md`
- `references/site-pattern-template.md`
- `references/quality_checklist.md`

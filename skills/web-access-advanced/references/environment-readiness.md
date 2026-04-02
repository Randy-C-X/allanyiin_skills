# Environment Readiness

這份文件專門處理「開始做網路任務前，要先確認哪些環境前提」。
重點不是教某個特定產品怎麼安裝，而是把前提抽象成通用能力檢查，讓 skill 可以跨不同 agent 與工具組合使用。

跨平台跨工具的重點不是只寫所有環境的最小交集，而是建立通用 readiness 通則，再對真的會改變行為的少數環境差異寫 overlay。若某個條件只屬於單一橋接器、單一瀏覽器或單一站點，就把它記成例外補充，不要把整份 readiness 改寫成該產品手冊。

## Readiness 原則

- 沒有 discovery 能力，就不能穩定處理「幫我查最新」這類任務。
- 沒有 page reading 或 raw transport，已知 URL 的抽取能力會很弱。
- 沒有 browser interaction，就不該承諾能處理登入態、動態 SPA、表單、檔案上傳或影片控制。
- 沒有 media capture，就不該承諾能對圖片 / 影片內容做可靠分析。
- 沒有 parallel workers，不影響單目標任務，但不應承諾高效率多目標分治。

## 開始前必查項

### 1. Discovery
- 是否有可用的搜尋或網址發現能力
- 是否能開啟搜尋結果或候選來源

### 2. Page reading
- 是否能讀取已知 URL 的頁面內容
- 是否能抽取正文、連結、標題或可視文字

### 3. Raw transport
- 是否能送 HTTP request
- 是否能查看 headers、原始 HTML、JSON 回應或網路請求

### 4. Browser interaction
- 是否有可控制的瀏覽器自動化能力
- 是否有真實或虛擬瀏覽器環境可用
- 是否能建立自己的工作頁籤 / 視窗，而不是直接污染使用者現有工作頁
- 是否具備截圖、點擊、輸入、滾動、上傳、等待載入等基本操作

### 5. Authentication / session
- 若目標站需要登入，是否已有登入態
- 若還沒有，是否需要使用者先登入或授權
- 是否有二次驗證、驗證碼、企業 SSO 等阻擋因素

### 6. Media capture
- 是否能取得圖片 / 影片 URL
- 若不能直取，是否至少能截圖或做視覺採樣

### 7. Parallel workers
- 是否支援 subagents / parallel workers
- 若支援，是否適合此任務

## 缺口回報格式

若能力不足，回報至少要包含：

1. 缺少哪一層能力
2. 這會阻擋哪個任務步驟
3. 若要繼續，使用者需要補什麼前提

例如：

- 缺少 browser interaction，因此目前無法處理登入後頁面與動態互動。
- 目前只有 discovery 與 page reading，所以我可以先找入口與讀公開頁，但不能承諾完成表單操作。

## Ask-first 邊界

- 需要使用者登入、授權、掃碼、輸入 MFA 時，先停下來請使用者介入。
- 需要安裝新的瀏覽器驅動、啟動遠端偵錯、修改本地瀏覽器設定、或開啟額外權限時，先說明原因，再請使用者確認。
- 不要因為想完成任務，就假設某些背景服務或本地代理一定存在。

## Overlay 使用規則

- 通則先行：先完成能力盤點，再看是否有例外覆蓋。
- 例外最小化：只有會改變 readiness 結論時才寫 overlay。
- 可回退：overlay 失效時，要能回到通則或退到較低能力層。
- 可驗證：overlay 要有明確驗證點，不接受只靠印象的「通常如此」。
- 若問題是 skill 安裝位置、宿主技能目錄或 runtime 路徑差異，載入 `references/openclaw-path-runtime-overlay.md`。
- 若問題是 WSL 到 Windows Chromium 的 CDP bridge / proxy / gateway / WebSocket，可達性，載入 `references/wsl-windows-chromium-cdp-bridge-overlay.md`。

## 與原版 web-access 的對應抽象

原版 skill 會做像是「檢查 Node / Chrome / remote debugging / proxy」這類前置確認。通用版不應把這些實作細節硬寫死，但要保留同一層意思：

- 有沒有瀏覽器控制能力
- 瀏覽器控制能力有沒有真的 ready
- 若沒 ready，缺的是執行環境、權限、登入態，還是連線橋接

也就是說，環境設定要從「檢查某個產品」提升成「檢查某種能力是否 ready」。
但若某些產品確實有少數關鍵前提，例如必須先有 live browser session、必須先打開特定權限、或必須先建立橋接連線，這些就應寫成 overlay，而不是整段刪掉。

# WSL Windows Chromium CDP Bridge Overlay

這份 overlay 專門處理下列混合環境：

- agent runtime 跑在 WSL / Linux 子系統
- 真正的 Chromium 系列瀏覽器跑在 Windows
- browser interaction 需要透過 CDP bridge / proxy 附著到 Windows 瀏覽器

它不處理 OpenClaw 技能目錄與 runtime 路徑問題；那些屬於另一份 OpenClaw path/runtime overlay。

## Scope

在這些訊號出現時載入本檔：

- 對話裡明講 `WSL`、`Windows`、`Edge Dev`、`Chrome DevTools`
- CDP 表面上有開，但 runtime 端打不到 `127.0.0.1:9222`
- 需要使用 `portproxy`、Windows 防火牆、WSL gateway、`/json/version`
- 已能讀 HTTP，但 WebSocket 仍失敗，且看到 `non-101 status code`

## General rule

一般通則是：

- 需要登入、互動或動態渲染時，升級到 browser interaction
- browser interaction readiness 只要確認有可控制的瀏覽器與可用橋接即可

## Override when

當 runtime 與瀏覽器不在同一個 OS / localhost 邊界時，通則要被覆蓋。這時候真正的問題常常不是：

- 瀏覽器沒開
- skill 本身沒裝好

而是：

- runtime 那一側根本打不到 Windows localhost
- 真正 listen 的不是你以為的那個瀏覽器品牌
- HTTP API 通了，但 CDP WebSocket 入口其實解析錯了

## Override action

### 1. 先把問題拆成兩層，不要混在一起查
- Windows 端是否真的有 Chromium CDP listener
- WSL 端是否真的打得到那個 listener

### 2. 分開驗證「瀏覽器層 OK」與「WSL 可達性 OK」
- 先確認 Windows 端是否真的有 Chromium 系列瀏覽器在 listen CDP port
- 不要把「WSL 連不到」誤判成「瀏覽器沒開 CDP」
- 先抓真實 listen process，再談品牌名稱；Edge Dev 也可能是有效的 Chromium CDP 提供者

### 3. 不要只測 `127.0.0.1`
- 在 WSL 裡，`127.0.0.1` 通常只代表 WSL 自己
- 應優先檢查：
  - WSL default gateway
  - `/etc/resolv.conf` nameserver
  - Windows 端是否用 `portproxy` 把 `127.0.0.1:<cdp-port>` 暴露成 WSL 可達的 `<gateway>:<proxy-port>`

### 4. 若需要跨 WSL -> Windows localhost，先建立系統級橋接
- 真正的主因常是 WSL 到 Windows localhost 的不可達
- `netsh interface portproxy` 與對應 firewall rule 是基礎設施，不是 skill 腳本可憑空取代的東西
- 若缺 admin 權限，不要硬試；直接回報需要系統管理員 PowerShell

### 5. browser readiness 不只看 TCP / HTTP，要看 WebSocket
- 先驗證 TCP 可達
- 再驗證 `/json/version` 可讀
- 最後用其中的 `webSocketDebuggerUrl` 當權威入口
- 不要只硬猜 `ws://host:port/devtools/browser`

### 6. 若 skill 內有檢查腳本或 proxy，應補這些能力
- 可用 env override 指定 host / port
- 能掃描常見 CDP ports 與 WSL gateway
- 優先從 `/json/version` 解析真實 `webSocketDebuggerUrl`
- 能把「HTTP 有通但 WS 升級失敗」當成獨立錯誤類型

## Fallback

若 bridge overlay 路徑仍失敗：

1. 回退到較低能力層，先做 discovery、page reading、raw transport 能做的部分
2. 明確回報目前卡在：
   - Windows 端是否有 CDP listener
   - WSL 到 Windows 的可達性
   - WebSocket URL 是否解析正確
3. 不要因為 browser readiness 失敗，就假裝整個網路任務都不能做

## Validation

至少依序驗證：

1. Windows 端確實有 Chromium 系列進程在 listen CDP port
2. WSL 端可打到正確的 gateway / proxied port
3. `http://<host>:<port>/json/version` 可讀
4. 其中的 `webSocketDebuggerUrl` 可用於成功建立 WS 連線
5. proxy 或 bridge 真的進入 `ready`，而不是只有 HTTP endpoint 活著

## Common traps

- 不要把「Chrome CDP 沒通」直接等同於「瀏覽器根本沒開」
- 不要只測 `127.0.0.1`
- 不要死盯品牌名，先確認誰真的在 listen
- 不要以為下了 `--remote-debugging-address=0.0.0.0` 就等於真的綁到 `0.0.0.0`
- `portproxy` 與 `New-NetFirewallRule` 需要 admin 權限
- TCP / HTTP 已通，不代表 WebSocket 一定能升級
- 連續失敗時不要只重複同一個假設，要換層次驗證

## Example overlay

### Overlay: wsl-windows-edge-dev-cdp-bridge
- Scope:
  - runtime 在 WSL，瀏覽器在 Windows，使用 Chromium CDP bridge
- General rule:
  - 需要 browser interaction 時，確認 bridge ready 後即可進瀏覽器層
- Override when:
  - Windows CDP 綁在 localhost，WSL 端無法直連
- Override action:
  - 先驗證 Windows 端 listener，再確認 WSL gateway / portproxy，再從 `/json/version` 取真實 WS URL
- Fallback:
  - browser 層未 ready 前，先退回 discovery / page reading / raw transport
- Validation:
  - proxy / bridge 必須真的 `ready`
  - 不能只靠 TCP success 或 `/json/version` success
- Evidence:
  - 2026-03-30，根據實際 WSL + Windows Edge Dev + portproxy 排障流程整理

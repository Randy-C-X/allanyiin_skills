# Exception Overlay Template

這份模板用來記錄「通則成立，但在特定條件下要被覆蓋」的例外。
它不是另一套主流程，也不是某個工具的完整說明書。

## 什麼時候該寫 overlay

- 某個工具或平台的特殊限制，會改變起點選擇
- 某個環境前提不滿足時，通則需要改走不同路徑
- 某種錯誤訊號在特定平台上有不同含義
- 某種媒體 / 動態內容在特定工具上會系統性失真

## 什麼時候不該寫 overlay

- 只是個人偏好
- 只是「這工具我比較熟」
- 還沒驗證過的猜測
- 不會實際改變行為的背景知識

## 格式

```md
## Overlay: <short-name>

- Scope:
  - 哪個平台、工具類型、站點類型、或環境條件下成立
- General rule:
  - 原本的通則是什麼
- Override when:
  - 在什麼條件下要覆蓋通則
- Override action:
  - 覆蓋後應改採什麼動作
- Fallback:
  - 覆蓋後若仍失敗，要怎麼回退到通則或下一層能力
- Validation:
  - 如何確認這個 overlay 真的適用
- Evidence:
  - 驗證日期、案例、或可回溯依據
```

## 例子

### Overlay: article-preprocessor-on-dashboard
- Scope:
  - 任何把頁面轉成閱讀模式 / Markdown 的 preprocessing 工具
- General rule:
  - 已知 URL 時，先走最低成本的頁面讀取路徑
- Override when:
  - 頁面是 dashboard、商品頁、重互動頁，而不是文章 / 文件頁
- Override action:
  - 不把 preprocessing 結果當主證據，改用 raw transport 或 browser interaction
- Fallback:
  - 若 raw transport 也無法解釋畫面內容，再升級到瀏覽器層
- Validation:
  - preprocessing 結果是否遺失關鍵區塊、數值、表格或互動狀態
- Evidence:
  - 2026-03-30，從多個商品頁與儀表板案例歸納

### Overlay: browser-bridge-needs-live-session
- Scope:
  - 任何需要附著到既有瀏覽器或遠端瀏覽器執行個體的 browser interaction 工具
- General rule:
  - 需要登入、互動或動態渲染時，升級到瀏覽器層
- Override when:
  - 瀏覽器橋接本身尚未 ready，或沒有可附著的瀏覽器 session
- Override action:
  - 先回報缺少的 readiness 條件，不承諾執行瀏覽器互動
- Fallback:
  - 能做的部分先退回 discovery、page reading 或 raw transport
- Validation:
  - 是否真的有可控制的 session、能否成功建立工作頁籤 / 視窗
- Evidence:
  - 2026-03-30，從原版 web-access 的前置檢查要求抽象而來

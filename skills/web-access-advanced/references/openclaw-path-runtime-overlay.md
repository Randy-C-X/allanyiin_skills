# OpenClaw Path Runtime Overlay

這份 overlay 只處理 OpenClaw 宿主本身的技能安裝位置、runtime 路徑與內文引用一致性問題。
它不處理 WSL <-> Windows 的 CDP bridge、gateway、`portproxy` 或 WebSocket 問題；那些屬於另一份 bridge overlay。

## Scope

在這些訊號出現時載入本檔：

- 對話裡明講 `OpenClaw`
- README / `SKILL.md` / scripts 出現 `~/.claude/...`、`~/.openclaw/...`、或其他宿主專屬路徑
- skill 已安裝，但內文或腳本仍引用錯的宿主技能目錄
- 問題核心是「skill 裝在哪」「宿主從哪裡載入」「腳本引用是否指向正確 runtime」

## General rule

一般通則是：

- skill 裝在宿主的正確技能目錄即可
- `SKILL.md`、scripts 與引用路徑應與實際宿主環境一致

## Override when

當 repo 原本以另一個宿主為中心撰寫，例如預設 Claude Code，而實際宿主是 OpenClaw 時，通則要被覆蓋。

這時真正的問題常常不是：

- skill 沒 clone 下來

而是：

- 裝在正確位置，但內文仍引用錯的宿主路徑
- 啟動腳本或相對說明仍假設 Claude runtime
- 使用者以為「repo 能裝」就等於「skill 內所有引用都正確」

## Override action

### 1. 先分開檢查「安裝位置」與「內文引用」
- skill 放在正確的 OpenClaw 技能目錄
- `SKILL.md`、scripts、README 中提到的宿主路徑也要同步一致

### 2. 不要原封不動照抄其他宿主的預設路徑
- 若看到 `~/.claude/skills/...`，先確認實際宿主是不是 Claude
- 若實際宿主是 OpenClaw，改以 OpenClaw 的技能目錄與 runtime 慣例為準

### 3. 路徑問題要先修，再查更深層問題
- 若 skill 內文引用錯誤路徑，後面的 dependency check、proxy 啟動、或 readiness 檢查都可能連鎖失真
- 先把宿主路徑與 skill 內容對齊，再往下排其他層

### 4. 路徑修正不是品牌替換而已
- 除了安裝位置，還要檢查：
  - 啟動腳本引用
  - dependency check 指令
  - 任何寫死宿主家目錄的說明

## Fallback

若 path/runtime overlay 處理後仍失敗：

1. 回到較低層，確認 skill 至少被宿主看見
2. 若 skill 已正確載入，下一步再分流到依賴檢查、browser readiness 或 bridge 問題
3. 不要把 runtime 路徑問題與網路可達性問題混成同一件事

## Validation

至少依序驗證：

1. skill 實際安裝位置與 OpenClaw 技能目錄一致
2. `SKILL.md` 中提到的宿主路徑與實際安裝位置一致
3. scripts 中若有寫死宿主路徑，已同步修正
4. 宿主實際能載入 skill，而不是只存在於檔案系統

## Common traps

- 不要看到 README 寫 `~/.claude/...` 就照抄
- 不要把「裝在對的位置」誤以為「skill 內容也都對」
- 不要在 runtime 路徑都還沒對齊前，就先懷疑 proxy 或 CDP

## Example overlay

### Overlay: openclaw-runtime-path-mismatch
- Scope:
  - skill 原本以 Claude 類宿主撰寫，但實際安裝在 OpenClaw
- General rule:
  - skill 安裝到宿主技能目錄即可
- Override when:
  - 內文或 scripts 仍指向其他宿主的家目錄
- Override action:
  - 先修正宿主路徑與 runtime 引用，再進入下一層依賴或網路檢查
- Fallback:
  - 若 OpenClaw 仍未載入 skill，先回報宿主技能目錄與載入問題
- Validation:
  - 安裝位置與內文引用都與 OpenClaw 一致
- Evidence:
  - 2026-03-30，根據實際 OpenClaw 技能安裝與路徑修正流程整理

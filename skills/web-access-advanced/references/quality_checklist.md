# Quality checklist

這份 checklist 用來記錄 `web-access-advanced` 是否符合 `skill-creator-advanced` 的 readiness gate。
本次 audit 以 `format_check.py`、`quick_validate.py`、`audit_skill_references.py`、`check_skill_name_surface.py` 與鄰近 skill 邊界檢查為基礎，並保留本 skill 的通用工具調度檢核項。

## Final gate
- Audit date: 2026-03-30
- Compliance level: 高
- Overall status: PASS
- Automated checks:
  - [x] `format_check.py` passed
  - [x] `quick_validate.py` passed
  - [x] `audit_skill_references.py` passed
  - [x] `check_skill_name_surface.py` passed
- Key observations:
  - [x] description 已明確聚焦在「能力層調度」而非單一工具品牌
  - [x] 已檢查與 `web-search-strategy`、`longdoc-evidence-reader`、`mcp-http-diagnostics` 的邊界
  - [x] `audit_skill_overlap.py` 顯示最近鄰包含 `web-search-strategy` 與 `longdoc-evidence-reader`，目前 description 已有足夠負邊界避免直接重疊
- Structural gaps to keep improving:
  - 目前無 blocking gaps；若後續 over-trigger，再優先收窄 description

## Format checks
- [x] skill folder 名稱符合 kebab-case
- [x] `SKILL.md` 存在且為 UTF-8
- [x] YAML frontmatter 結構完整，且包含 `name`、`description`、`version`
- [x] `references/quality_checklist.md` 已存在且已依本次修改更新
- [x] `SKILL.md` 內提到的本地 `references/`、`assets/` 路徑都存在
- [x] skill folder 內沒有 `README.md`
- [x] 對外內容沒有殘留 `[TODO]`

## Requirement and policy checks
- [x] skill 只負責一個主要工作，邊界與 handoff 清楚
- [x] description 有寫何時用、何時不用、成功輸出長什麼樣
- [x] 有獨立 `role` 區塊
- [x] 有獨立 `decision_boundary` 區塊
- [x] workflow 每一步都有 input / output / validation
- [x] output contract 明確，不靠臨場自由發揮
- [x] default follow-through policy 有寫清楚哪些可直接做、哪些必須先問
- [x] tool rules 已抽象成能力層，不綁死單一工具名
- [x] examples 存在且能支撐輸出品質
- [x] eval / regression gate 已建立基本骨架

## Common error checks
- [x] 沒有失效的本地引用路徑
- [x] 沒有互相矛盾的規則散落在 `SKILL.md` 與 `references/`
- [x] 沒有把單次事故心得寫成無條件規則
- [x] 沒有把高風險外部副作用誤標成可直接執行
- [x] 沒有用「所有上網任務都歸我」的寬 description 去硬搶鄰近 skill
- [x] 沒有擅自修改與本次任務無關的其他 skill

## Skill-specific checks

### Capability routing
- [x] 明確要求先盤點可用能力，再選起點
- [x] 明確區分 discovery、page reading、raw transport、browser interaction、media capture、parallel workers
- [x] 明確要求升級必須基於證據，而非工具偏好
- [x] 明確保留「站內生成 URL 比手刻 URL 可靠」這類可通用技術事實
- [x] 已把 OpenClaw path/runtime 與 WSL <-> Windows Chromium CDP bridge 拆成兩層 overlay，而非污染主流程

### Boundary control
- [x] 已將純搜尋策略排除到 `web-search-strategy`
- [x] 已將長文件閱讀排除到 `longdoc-evidence-reader`
- [x] 已將 MCP endpoint 診斷排除到 `mcp-http-diagnostics`
- [x] 已保留 `skill-creator-advanced` 作為後續 skill 化 / benchmark handoff

### Freshness and verification
- [x] 已明寫最新資訊與高時效任務必須真的上網查
- [x] 已明寫搜尋與聚合平台只負責發現，不直接證明真偽
- [x] 已明寫平台錯誤提示可能來自錯的存取方式，而非內容真的不存在

## Maintenance
- [x] `assets/evals/evals.json` 已改成真實場景
- [x] `assets/evals/regression_gates.json` 已設定基本門檻
- [x] 自動檢查結果已回填到 Final gate

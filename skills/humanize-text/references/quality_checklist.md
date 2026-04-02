# Quality checklist

這份 checklist 用來記錄 humanize-text 目前是否符合 `skill-creator-advanced` 的 readiness gate 規範。
本次 audit 以 `quick_validate.py`、`format_check.py`、`audit_skill_references.py` 與 `SKILL.md` 結構掃描為基礎，並保留 skill 專屬檢核項。

## Final gate
- Audit date: 2026-03-24
- Compliance level: 中
- Overall status: PARTIAL
- Automated checks:
  - [x] `quick_validate.py` passed
  - [x] `format_check.py` passed
  - [x] `audit_skill_references.py` passed
- Key observations:
  - 自動檢查全數通過。
  - 本次將舊 checklist 升級為 readiness gate 結構。
- Structural gaps to keep improving:
  - 缺少明確 role 區塊
  - 缺少明確 decision boundary 區塊
  - default follow-through policy 不夠明示
  - 缺少 worked examples / examples 區塊

## Format checks
- [x] skill folder 名稱符合 kebab-case
- [x] `SKILL.md` 存在且通過基本 frontmatter 驗證
- [x] `format_check.py` 為 0 errors / 0 warnings
- [x] `SKILL.md` 內提到的本地 `scripts/`、`references/`、`assets/` 路徑都存在
- [x] `references/quality_checklist.md` 已存在且已依本次 audit 更新
- [x] `SKILL.md` 中沒有待清理的 `TODO` / `[TODO]`

## Requirement and policy checks
- [x] `SKILL.md` 有明確 workflow / instructions
- [ ] 有獨立 `role` 區塊或等價角色定義
- [ ] 有獨立 decision boundary 區塊或等價使用邊界
- [x] 有明確 output contract / output shape 要求
- [ ] 有明確 default follow-through policy / ask-first 邊界
- [x] 有工具或路由使用規則
- [ ] 有 worked examples / examples 支撐輸出品質

## Common error checks
- [x] 沒有失效的本地引用路徑
- [x] frontmatter / 命名 / description 沒有被 validator 擋下
- [x] 結構與文字格式沒有被 linter 擋下
- [ ] readiness gate 所期待的關鍵區塊已完整具備
- [x] checklist 已與新版 readiness gate 結構對齊

## Skill-specific checks
Use this checklist before packaging or shipping a new version.

### Structure
- [ ] Folder name is kebab-case
- [ ] SKILL.md exists
- [ ] YAML frontmatter starts and ends with ---
- [ ] Frontmatter has name and description
- [ ] No README.md inside skill folder

### Triggering
- [ ] Triggers on obvious "humanize / 去 AI 味 / 改自然 / 不要列點" queries
- [ ] Triggers on zh, en, and mixed-language paraphrases
- [ ] Does not trigger on bytes/time/number humanize library requests
- [ ] Does not trigger on detector evasion or cheating requests
- [ ] Does not steal pure translation, research, or spec-writing queries

### Functionality
- [ ] Core workflow preserves meaning and key terms
- [ ] Traditional Chinese guidance is explicit and actionable
- [ ] Output defaults to paragraph prose
- [ ] Output contains no bullet or ordered lists
- [ ] Output does not promise detector bypass
- [ ] Output does not fabricate personal experience

### Maintenance
- [ ] Trigger evals are saved in references/trigger-evals.json
- [ ] Functional evals are saved in assets/evals/evals.json
- [ ] Regression gates are defined in assets/evals/regression_gates.json
- [ ] No-list checker script exists and is documented

# Quality checklist

這份 checklist 用來記錄 concept-alignment 目前是否符合 `skill-creator-advanced` 的 readiness gate 規範。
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
  - output contract 不夠明示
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
- [ ] 有明確 output contract / output shape 要求
- [x] 有明確 default follow-through policy / ask-first 邊界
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
- [ ] `SKILL.md` exists and is valid UTF-8
- [ ] YAML frontmatter contains `name` and `description` only in allowed top-level keys
- [ ] No `README.md` inside the skill folder
- [ ] `references/output-template.md` and `references/diagram-selection.md` exist
- [ ] `assets/evals/evals.json` and `assets/evals/regression_gates.json` are valid JSON

### Triggering
- [ ] Triggers on obvious requests like "先做概念對齊" and "先不要執行，先查背景"
- [ ] Triggers on concept-alignment / background-research paraphrases
- [ ] Does NOT trigger on direct execution, file-summary-only, or Mermaid-only requests
- [ ] Does NOT steal tasks that should go to `web-search-strategy`, `longdoc-evidence-reader`, or output-generation skills
- [ ] Works for zh-TW, English terms, and mixed-language prompts

### Output contract
- [ ] First heading is exactly `## Concept Alignment`
- [ ] Output then uses exactly these three `###` headings in order:
- [ ] `### [關鍵概念]定義`
- [ ] `### 收集背景知識`
- [ ] `### 重大影響的具體事件`
- [ ] Does not append extra conclusion, action plan, or final deliverable unless the user explicitly asks
- [ ] Does not use canvas

### Research quality
- [ ] Web research is mandatory, not optional
- [ ] Time-sensitive facts are verified with current sources
- [ ] Important claims include source annotations
- [ ] Relative dates are converted into concrete dates when needed
- [ ] Units, currencies, jurisdictions, and date ranges are clarified
- [ ] Facts, inference, and bias/stereotype notes are clearly separated
- [ ] Laws cite the law name, jurisdiction, and article/section when relevant
- [ ] Papers include source and abstract-level summary in the writer's own words

### Visualization
- [ ] Mermaid is only used when it improves clarity
- [ ] Diagram type matches the information shape
- [ ] Diagrams include source annotations beneath the code block
- [ ] Diagram text is short enough to render cleanly and avoids obvious Mermaid breakers

### Scope discipline
- [ ] The skill does not execute the task body
- [ ] It stops after delivering concept alignment
- [ ] It directly corrects false user premises when evidence contradicts them
- [ ] It asks follow-up questions only when ambiguity would materially change the research route

# Quality checklist

這份 checklist 用來記錄 `markdown-anything` 是否已達到可驗證、可發佈、可維護的 readiness 狀態。
本次檢核依 `skill-creator-advanced` 的格式、邊界、輸出契約、鄰近技能衝突與 eval 資產要求整理。

## Final gate
- Current version reviewed: `2026.3.31`
- Overall status: `PASS`
- Blocking issues:
  - [x] 無
  - [ ] 有，詳列於下
- Evidence / commands run:
  - [x] repo-level `validate_skills.py`
  - [x] `python skills/skill-creator-advanced/scripts/format_check.py skills/markdown-anything`
  - [x] `python skills/skill-creator-advanced/scripts/quick_validate.py skills/markdown-anything`
  - [x] `python skills/skill-creator-advanced/scripts/audit_openclaw_frontmatter.py skills/markdown-anything`
  - [x] `python skills/skill-creator-advanced/scripts/audit_skill_references.py skills/markdown-anything`
  - [x] `python skills/skill-creator-advanced/scripts/audit_unreferenced_files.py skills/markdown-anything`
  - [x] repo name-surface audit
  - [x] repo overlap audit (`--top-k 5`)
- Notes:
  - skill-specific checks 全數通過。
  - repo-level `validate_skills.py` 有失敗，但原因來自既有 skills `financial-checkup`、`image-generation`、`knowledge-framework`、`taiwan-braille-converter`，不是 `markdown-anything` 本身。

## Format checks
- [x] Folder name is kebab-case
- [x] `SKILL.md` exists (case-sensitive)
- [x] YAML frontmatter starts/ends with `---`
- [x] Frontmatter has `name` + `description`
- [x] No `<` or `>` in frontmatter
- [x] `references/quality_checklist.md` is present and updated for this review
- [x] `scripts/`, `references/`, and `assets/` have no intentionally保留以外的說明缺口
- [x] No `README.md` inside the skill folder

## Requirement and policy checks
- [x] Triggers on obvious queries
- [x] Triggers on paraphrases
- [x] Does NOT trigger on unrelated queries
- [x] Does NOT steal queries from neighboring skills
- [x] Works on expected language variants
- [x] Supported / unsupported hosts are explicitly documented
- [x] Description clearly says when to use and when NOT to use the skill
- [x] Skill has one clear primary job
- [x] Instructions use imperative steps with input/output/validation
- [x] Opening summary / positioning paragraphs stay descriptive; workflow uses actionable instructions
- [x] Core workflow covers source classification -> route selection -> conversion -> QA -> handoff
- [x] Errors handled with actionable guidance
- [x] Output matches required structure
- [x] Output contract is explicit
- [x] Default follow-through policy is explicit
- [x] Examples exist when style/format quality matters
- [x] Tool rules are explicit
- [x] Core skill pack is kept separate from host wrappers / manifests
- [x] Auth / approval / persistence expectations are explicit
- [x] Mutable state / cache / auth artifacts are NOT stored inside the skill folder

## Common error checks
- [x] No missing local paths referenced from `SKILL.md` or `references/*.md`
- [x] No unexplained orphan files remain in `scripts/`, `references/`, or `assets/`
- [x] No contradictory rules between `SKILL.md`, `references/`, and `assets/`
- [x] No release-blocking `[TODO]` placeholders remain in user-facing instructions
- [x] No hidden side effects bypass the stated follow-through policy
- [x] Neighbor-skill overlap / negative triggers were reviewed after the latest changes
- [x] Host wrappers do NOT fork or silently rewrite the core workflow

## Skill-specific checks
- [x] 已明確區分本地文件路由、一般 URL 路由、平台專用路由與 handoff 路由
- [x] 已把第三方代理的 ask-first 邊界寫清楚
- [x] 已把 Feishu / WeChat / YouTube 的特例與停止條件寫清楚
- [x] 已把 Windows / WSL 路徑風險寫入 tool rules
- [x] 已提供至少 3 個 functional tests 與 1 組 regression gates

## Maintenance
- [x] Version bumped in top-level version
- [ ] Changes documented outside the skill folder if this version is to be published
- [x] Evals saved to `assets/evals/evals.json`
- [x] Regression gates defined in `assets/evals/regression_gates.json`
- [x] ROI review completed
- [x] Long workflows are split into stages
- [x] Model-specific notes added for GPT-style and reasoning models

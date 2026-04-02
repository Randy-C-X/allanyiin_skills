# Quality checklist

Use this checklist before packaging or shipping a new version.

## Structure
- [ ] Folder name is kebab-case
- [ ] SKILL.md exists (case-sensitive)
- [ ] YAML frontmatter starts/ends with ---
- [ ] Frontmatter has name + description
- [ ] No < or > in frontmatter
- [ ] No README.md inside skill folder

## Triggering
- [ ] Triggers on obvious queries
- [ ] Triggers on paraphrases
- [ ] Does NOT trigger on unrelated queries
- [ ] Does NOT steal queries from neighboring skills
- [ ] Works on expected language variants
- [ ] 不會把一般潤稿、翻譯、spec、簡報規劃誤判成框架套用任務

## Functionality
- [ ] Core workflow works end-to-end
- [ ] Errors handled with actionable guidance
- [ ] Output matches required structure
- [ ] 先列框架名稱、定義與理由，再進行改寫
- [ ] 選到 SWOT 時一定有 TOWS
- [ ] 沒有合理框架時，精確回覆「無可套用之框架」

## Maintenance
- [ ] Version bumped in top-level version
- [ ] Changes documented (outside the skill folder, e.g., repo release notes)
- [ ] Evals saved to assets/evals/evals.json (if benchmarking this skill)
- [ ] Regression gates defined (if benchmarking this skill)
- [ ] ROI review completed
- [ ] `references/framework-catalog.tsv` 與 `references/framework-selection-guide.md` 同步更新

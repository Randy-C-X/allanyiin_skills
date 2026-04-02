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

## Functionality
- [ ] Core workflow works end-to-end
- [ ] Errors handled with actionable guidance
- [ ] Output matches required structure
- [ ] 不會在完成 A→D（或 E→D）前就生成圖片
- [ ] 提案數量符合使用者要求；未指定且屬於開放式提案時才預設 2 組
- [ ] 多個提案必定各自生成一張獨立圖片（不合併）
- [ ] 工程整合任務會提供可執行命令、腳本或後端實作，而不是只停在概念
- [ ] 不會把 `@current_node` / `@is_finished` 等內部狀態輸出給使用者

## Maintenance
- [ ] Version bumped in metadata
- [ ] Changes documented (outside the skill folder, e.g., repo release notes)

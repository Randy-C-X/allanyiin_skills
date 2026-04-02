# Quality checklist

Use this checklist before packaging or shipping a new version.
Mark each item with pass/fail evidence instead of treating it like a passive note.

## Final gate
- Current version reviewed: `2026.3.26.1`
- Overall status: `PASS`
- Blocking issues:
  - 無
- Evidence / commands run:
  - `python skills\skill-creator-advanced\scripts\check_skill_name_surface.py .`
  - `python skills\skill-creator-advanced\scripts\format_check.py skills\earnings-call-interpretation`
  - `python skills\skill-creator-advanced\scripts\quick_validate.py skills\earnings-call-interpretation`
  - `python skills\skill-creator-advanced\scripts\audit_skill_references.py skills\earnings-call-interpretation`
  - `python skills\skill-creator-advanced\scripts\audit_openclaw_frontmatter.py skills\earnings-call-interpretation`
  - `python skills\skill-creator-advanced\scripts\package_skill.py skills\earnings-call-interpretation dist`

## Format checks
- [x] Folder name is kebab-case
- [x] `SKILL.md` exists (case-sensitive)
- [x] YAML frontmatter starts/ends with `---`
- [x] Frontmatter has `name` + `description`
- [x] No `<` or `>` in frontmatter
- [x] `references/quality_checklist.md` is present and updated for this review
- [x] No `README.md` inside the skill folder

## Requirement and policy checks
- [x] Triggers on obvious queries
- [x] Triggers on paraphrases
- [x] Does NOT trigger on unrelated queries
- [x] Does NOT steal queries from neighboring skills
- [x] Works on expected language variants
- [x] Description clearly says when to use and when NOT to use the skill
- [x] Skill has one clear primary job
- [x] Instructions use imperative steps with input/output/validation
- [x] Core workflow works end-to-end
- [x] Errors handled with actionable guidance
- [x] Output matches required structure
- [x] Output contract is explicit
- [x] Default follow-through policy is explicit
- [x] Examples exist when style/format quality matters
- [x] Tool rules are explicit if the skill uses tools

## Common error checks
- [x] No missing local paths referenced from `SKILL.md`
- [x] No contradictory rules between `SKILL.md`, `references/`, and `scripts/`
- [x] No release-blocking placeholder markers remain in user-facing instructions
- [x] No hidden side effects bypass the stated follow-through policy
- [x] Neighbor-skill overlap / negative triggers were reviewed after the latest changes

## Maintenance
- [x] Version bumped in top-level version
- [ ] Changes documented (outside the skill folder, e.g., repo release notes)
- [x] Evals saved to assets/evals/evals.json (if benchmarking this skill)
- [x] Regression gates defined (if benchmarking this skill)
- [x] ROI review completed
- [x] Long workflows are split into stages or multi-turn steps when appropriate
- [x] Model-specific notes added if GPT-style and reasoning models need different guidance

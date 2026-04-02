# Quality checklist

## Skill structure
- [ ] Folder name is kebab-case
- [ ] SKILL.md exists
- [ ] YAML frontmatter contains only allowed keys
- [ ] No README.md exists inside the skill folder

## Conversion correctness
- [ ] Every Chinese syllable gets a tone cell
- [ ] Compound finals are matched before simple finals
- [ ] Reverse conversion returns Zhuyin before Chinese candidates
- [ ] Ambiguity is surfaced, not hidden

## Engineering quality
- [ ] Validation script passes
- [ ] Example command for forward conversion works
- [ ] Example command for reverse conversion works
- [ ] Package can be created successfully

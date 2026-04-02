# Quality Checklist

在更新或發版這個 skill 前，至少做以下檢查。

## Structure
- [ ] 資料夾名稱、frontmatter `name`、與技能實際用途一致
- [ ] `SKILL.md`、`references/`、`assets/evals/` 可正常讀取
- [ ] 沒有把大段監理內容硬塞進 `SKILL.md`
- [ ] 沒有在 skill folder 放 `README.md`

## Triggering
- [ ] 會在「財務健檢 / 保單健檢 / 家庭現金流 / 小企業加家庭」等明確請求觸發
- [ ] 不會去搶報稅、選股、法務爭議、一般產品 spec 的任務
- [ ] 中英混合用語如 `IRR`、`surrender value`、`cashflow stress test` 可命中

## Method quality
- [ ] 明確區分官方/監理門檻、實務門檻、案例假設
- [ ] 至少同時檢查現金流與保障，不會只看單一比率
- [ ] 小企業案例有把家庭與企業分帳
- [ ] 沒有用缺漏資料硬算解約金、IRR 或條款品質

## Output quality
- [ ] 有執行摘要、假設、原始資料摘要、指標表、分級、優先序、建議、來源
- [ ] 使用者能直接看懂先處理什麼、原因是什麼
- [ ] 視需要提供 Mermaid 流程圖或視覺化草稿

## Source quality
- [ ] 官方來源優先於行銷資料
- [ ] 國際標準與原始文獻只用來補方法論，不取代台灣監理脈絡
- [ ] 引用來源能對應到實際用到的公式或規範

## Maintenance
- [ ] `assets/evals/evals.json` 已包含 happy path、edge case、negative trigger
- [ ] `regression_gates.json` 與目前 skill 範圍一致
- [ ] 若新增新的門檻或來源，已同步更新 `references/source-map.md`

# Indicator Catalog

本檔提供最常用的財務健檢與保單健檢指標。實際交付時，至少挑選與案件範圍直接相關的核心指標，不必每次把全部指標都算完。

## 財務健檢指標

| 指標 | 公式 | 示例 | 解讀 | 來源層級 |
| --- | --- | --- | --- | --- |
| 總資產 A | `sum(assets)` | 14,800,000 | 所有結構比率分母基礎 | 通用財務概念 |
| 總負債 L | `sum(liabilities)` | 9,250,000 | 要區分短期與長期 | 通用財務概念 |
| 淨值 NW | `A - L` | 5,550,000 | 財務體質快照 | 通用財務概念 |
| 負債比率 DR | `L / A` | 62.5% | 槓桿強度；需搭配現金流看 | 通用財務概念 |
| 負債權益比 D/E | `L / (A - L)` | 1.67 | 企業與家庭都可看 | 聯徵中心公式系統 |
| 房貸 LTV | `mortgage_balance / home_value` | 75.0% | 反映房產槓桿與再融資彈性 | 金融智慧網房貸脈絡 |
| 家庭短期償債能力 SSR | `liquid_assets / short_term_debt` | 3.0 | 小於 1 代表短壓高 | 實務門檻 |
| 流動比率 CR | `current_assets / current_liabilities` | 1.67 | 企業短期償債能力 | 聯徵中心公式系統 |
| 速動比率 QR | `(current_assets - inventory) / current_liabilities` | 1.0 | 排除存貨變現風險 | 聯徵中心公式系統 |
| 營運資金 WC | `current_assets - current_liabilities` | 600,000 | 短期緩衝墊 | 通用財務概念 |
| 緊急預備金月數 EFM | `liquid_assets / monthly_essential_expense` | 10.14 月 | 常見實務區間約 3-12 月 | 實務門檻 |
| 生活週轉金月數 WCM | `liquid_assets / monthly_disposable_income` | 8.33 月 | 過低抗風險差，過高可能閒置 | 實務門檻 |
| 年儲蓄率 SR | `annual_saving / annual_disposable_income` | 11.0% | 長期目標的核心輸入 | 金融智慧網脈絡 |
| 月自由現金流 FCFm | `monthly_income - monthly_expense` | 6,000 | 支撐保費與投資的真實空間 | 金融智慧網收支脈絡 |
| 自由現金流率 FCF% | `FCFm / monthly_income` | 6.7% | 接近 0 時最容易中斷長期方案 | 實務門檻 |
| 債務支付率 DSR | `monthly_debt_payment / monthly_income` | 42.2% | 固定本息對現金流壓力 | 金融智慧網房貸/負債脈絡 |
| 房費負擔率 HCR | `monthly_housing_cost / monthly_income` | 33.3% | 房貸容易擠壓保障與儲蓄 | 金融智慧網房貸脈絡 |
| 退休替代率 RR | `retirement_target_income / pre_retirement_income` | 70% | 屬目標假設，不是法定值 | OECD/退休規劃慣例 |
| 退休需求資本 PVret | `PMT * (1 - (1 + r)^-n) / r` | 16,399,703 | 將退休支出轉成退休時點現值 | 通用金融數學 |
| 退休準備率 FR | `retirement_assets / PVret` | 8.0% | 代表距離目標還有多遠 | ISO 流程下的分析評估 |
| 退休需新增年提撥 C | `(FVtarget - FVcurrent) / (((1 + r)^n - 1) / r)` | 277,364/年 | 缺口要轉成可執行提撥 | 通用金融數學 |
| 投資年化報酬 CAGR | `((prod(1 + r_t))^(m / T)) - 1` | 9.6% | 要用幾何報酬，不要直接平均乘年化 | 投資績效基本概念 |
| 年化波動 sigma | `stdev(r) * sqrt(m)` | 4.77% | 風險代理，不等於全部風險 | 風險管理常用方法 |
| 夏普比率 Sharpe | `(Rp - Rf) / sigma_p` | 1.80 | 比較風險調整後效率 | Sharpe 1966 |
| 最大回撤 MDD | `max((peak - trough) / peak)` | 2.0% | 反映歷史最深跌幅 | 風險管理常用方法 |
| 風險值 VaR | `quantile(loss_distribution, confidence)` | 99% quantile | 法規與風控常用下行損失量化 | 投資型保險風控脈絡 |
| 現金轉換週期 CCC | `DSO + DIO - DPO` | 54.75 天 | 企業現金被營運占用天數 | 聯徵中心公式系統 |
| 利息保障倍數 ICR | `EBIT / interest_expense` | 3.33 | 企業利息支撐能力 | 通用企業分析 |
| 債務償付保障 DSCR | `cash_available_for_debt_service / debt_service` | 2.00 示意 | 與銀行授信與現金流壓力高度相關 | 通用企業分析 |

## 保單健檢指標

| 指標 | 公式 | 示例 | 解讀 | 來源層級 |
| --- | --- | --- | --- | --- |
| 年度總保費 Py | `sum(annual_premiums)` | 54,800 | 後續所有保費壓力比率分母 | 適合度/需求脈絡 |
| 保費負擔率 PBR | `Py / disposable_income` | 4.57% | 可對照 10% 指引 | 金融智慧網引用公會實務指引 |
| 保費/自由現金流比 PFCF | `Py / annual_free_cash_flow` | 76% | 高時最易失繳或早解 | 長期繳費可持續性 |
| 壽險保障總額 S | `sum(sum_insured)` | 4,000,000 | 先盤點現有保障量 | 基本保險盤點 |
| 壽險保障倍數 LM | `S / gross_income` | 2.67 倍 | 只能做初篩，不能取代需求法 | 實務簡化法 |
| 需求法壽險需求額 Need | `debt + responsibility_fund + pv_of_support - usable_assets` | 9,300,000 | 最重要的可解釋步驟 | 適合度與需求原則 |
| 壽險保障缺口 Gap | `max(Need - S, 0)` | 5,300,000 | 決定要補多少 | 需求法延伸 |
| 房貸覆蓋率 MCR | `S / mortgage_balance` | 44% | 若家屬需保住房產，通常希望更高 | 房貸風險脈絡 |
| 失能收入替代率 DIR | `monthly_disability_benefit / monthly_essential_expense` | 40.5% | 多數家庭真正怕的是長期失能 | 適合度與保障需求 |
| 醫療額度充足度 MAR | `medical_limit / target_out_of_pocket_risk` | 60% | 需結合家庭承受能力 | 實務假設值 |
| 保單現金價值 | 依保單或公司揭露 | 150,000 | 可視為流動資產，但不可忽略解約成本 | 人身保險資訊公開 |
| 解約金 | `CV_t = V'_t * (1 - SC_t)` 或依商品公式 | 140,000 | 退出時可回收現金 | 保險公司資訊公開 |
| 解約費用率 SCR | `1 - (surrender_value / cash_value)` | 6.7% | 越高越不適合當短期資金池 | 保險公司資訊公開 |
| 現金價值比率 CVR | `cash_value / cumulative_premium` | 83.3% | 判斷目前解約損失量級 | 早解風險分析 |
| 保單 IRR 至當下 | `irr(policy_cashflows_to_today)` | -10.2% | 早期解約常顯著為負 | IRR 金融數學 |
| 保單 IRR 至目標年 | `irr(policy_cashflows_to_target)` | 3.52% | 長期持有可能與當下解約不同 | IRR 金融數學 |
| 回收期 Payback | `min(t where surrender_value >= cumulative_premium)` | 第 13 年 | 過長時中斷風險高 | 實務分析法 |
| 投資型費用率 FER | `period_fees / period_premium` | 16% | 看費用侵蝕程度 | 投資型保險揭露 |
| 投資型績效含撥回 | `(NAV1 - NAV0 + distribution) / NAV0` | 依 NAV 計 | 避免把本金撥回誤當收益 | 投資型保險揭露 |
| 投資型績效不含撥回 | `(NAV1 - NAV0) / NAV0` | 依 NAV 計 | 與含撥回一起看 | 投資型保險揭露 |
| 續保穩定性分數 RS | `sum(weight_i * score_i)` | 0-1 分制示意 | 保證續保通常高於可調整續保 | 條款量化模板 |
| 等待期/除外風險分數 ER | `sum(weight_i * score_i)` | 0-1 分制示意 | 讓條款品質可比較 | 條款量化模板 |
| 替代成本 RC | `(new_premium - old_premium) / old_premium` | +16.7% | 換約要考慮年齡、健康、等待期 | 適合度與長期負擔 |

## Interpretation rules

- 任何單一比率都不能直接當結論，至少要搭配一個結構比率與一個現金流比率。
- 保單 IRR 是工具，不是裁判。保障目的、條款品質與可持續繳費能力同樣重要。
- 用戶未提供資料時，以案例值示範可以，但一定要標成假設。

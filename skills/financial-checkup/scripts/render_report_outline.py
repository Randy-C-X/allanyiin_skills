#!/usr/bin/env python3
"""Render a markdown outline for Taiwan financial/insurance checkup reports."""

from __future__ import annotations

import argparse
from pathlib import Path


TEMPLATES = {
    "individual": """# 財務健檢與保單健檢報告

## 1. 執行摘要
- 受檢對象：
- 核心風險：
- 優先處理順序：

## 2. 假設與資料限制
- 期間：
- 幣別：
- 未提供資料：
- 案例假設：

## 3. 原始資料摘要
### 3.1 收入與支出
### 3.2 資產與負債
### 3.3 保單摘要

## 4. 財務健檢指標
- 淨值
- 緊急預備金月數
- 自由現金流與自由現金流率
- DSR / 房費負擔率
- 退休缺口與新增提撥

## 5. 保單健檢指標
- 年度總保費與保費負擔率
- 保費 / 自由現金流比
- 壽險需求與保障缺口
- 房貸覆蓋率 / 失能收入替代率
- 現金價值 / 解約金 / IRR

## 6. 紅黃綠分級
| 模組 | 狀態 | 觀察 |
| --- | --- | --- |
| 現金流 |  |  |
| 緊急預備金 |  |  |
| 保障缺口 |  |  |
| 保費可持續性 |  |  |

## 7. 優先處理清單
1.
2.
3.

## 8. Mermaid 流程圖
```mermaid
flowchart TD
  A[定義對象與範圍] --> B[資料蒐集]
  B --> C[資料標準化]
  C --> D[財務健檢]
  C --> E[保單健檢]
  D --> F[紅黃綠分級]
  E --> F
  F --> G[優先處理清單]
  G --> H[追蹤與複檢]
```

## 9. 建議與下一次追蹤點

## 10. 來源清單
""",
    "family": """# 家庭財務健檢與保單健檢報告

## 1. 執行摘要
- 家庭結構：
- 核心目標：
- 核心風險：

## 2. 假設與資料限制

## 3. 家庭原始資料摘要
### 3.1 家庭現金流
### 3.2 家庭資產負債
### 3.3 家庭保單
### 3.4 共同目標

## 4. 家庭財務健檢指標

## 5. 保單健檢指標

## 6. 家庭風險分級

## 7. 優先處理清單

## 8. 視覺化草稿
- 資產結構圓餅圖
- 月度收支折線圖
- 壽險需求/現有保障/缺口長條圖

## 9. 建議與追蹤頻率

## 10. 來源清單
""",
    "sme-household": """# 家庭兼小企業財務健檢報告

## 1. 執行摘要
- 家庭核心風險：
- 企業核心風險：
- 風險外溢點：

## 2. 假設與資料限制

## 3. 原始資料摘要
### 3.1 家庭資料
### 3.2 企業資料
### 3.3 保單資料

## 4. 家庭財務健檢

## 5. 企業財務健檢
- 流動比率
- 速動比率
- 營運資金
- CCC
- ICR / DSCR

## 6. 保單與關鍵人風險

## 7. 紅黃綠分級與優先處理順序

## 8. Mermaid 流程圖
```mermaid
flowchart TD
  A[家庭資料] --> C[資料標準化]
  B[企業資料] --> C
  C --> D[家庭財務健檢]
  C --> E[企業財務健檢]
  C --> F[保單健檢]
  D --> G[紅黃綠分級]
  E --> G
  F --> G
  G --> H[優先處理清單]
```

## 9. 建議與監控週期

## 10. 來源清單
""",
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mode",
        choices=sorted(TEMPLATES.keys()),
        default="individual",
        help="Report mode to render.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        help="Optional output file path. Defaults to stdout.",
    )
    args = parser.parse_args()

    content = TEMPLATES[args.mode]

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(content, encoding="utf-8")
    else:
        print(content)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Taiwan Braille Rulebook

## Core principle

台灣注音式國語點字的轉換主軸是：

中文 → 注音（含聲調）→ 點字

反向：

點字 → 注音 → 中文候選

因此規則可分成：

1. 語音決策：決定讀音。
2. 音節解析：聲母 / 韻母或結合韻 / 聲調。
3. 點字映射：把音節結構映射到 braille cells。
4. 中文候選：僅在反向時出現，並且可能歧義。

## Tone handling

- 第一聲不可省略。
- 第二、三、四聲各有固定 tone cell。
- 輕聲與第一聲不同。
- 每個音節的最後一格是 tone cell。

## Compound finals

下列複合韻/結合韻必須優先匹配，不可在轉換過程中拆成較小單位：

- ㄧㄚ ㄧㄛ ㄧㄝ ㄧㄞ ㄧㄠ ㄧㄡ ㄧㄢ ㄧㄣ ㄧㄤ ㄧㄥ
- ㄨㄚ ㄨㄛ ㄨㄞ ㄨㄟ ㄨㄢ ㄨㄣ ㄨㄤ ㄨㄥ
- ㄩㄝ ㄩㄢ ㄩㄣ ㄩㄥ

## Reverse translation policy

braille → zhuyin 是規則型反解。

zhuyin → chinese 是候選生成，不應假裝唯一確定。實作上：

- 先查詞級反向詞典。
- 再查字級同音候選。
- 若候選不唯一，回覆中必須顯示歧義。

## Punctuation and mixed scripts

本 skill 的核心聚焦中文音節。標點與混排在工程整合時應外掛表處理，不應在核心音節轉換器內硬編碼不完整規格。

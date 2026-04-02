# Test plan

## Trigger tests

### Should trigger
- 幫我解讀這場 ASML earnings call，重點看 management 停止提供某 KPI 的含義。
- 比較 Microsoft 最近兩季 earnings call transcript，Q&A 跟 guidance 有沒有變保守。
- 幫我看這份 results package，判斷 management 是否在強調 constant currency 來淡化名目成長。
- 看這場法說 analyst 一直追問但 management 沒正面回答的主題是什麼。
- 請把這場法說會按發言人整理，標示 CEO / CFO / 分析師角色，並把每個人提到的內容按現在、短期、長期與商機、風險切格。

### Should not trigger
- 把這份逐字稿翻成中文。
- 幫我列出 transcript 裡提到 capex 的所有段落。
- 今天法說會完這檔股票可不可以追。
- 先介紹什麼是 Reg FD / MAR / APM。

### Near miss
- 使用者同時提供 transcript 與 10-Q，但真正要的是三表與會計口徑。
- 使用者說要解讀法說，其實只需要把簡報改寫成 memo。
- 使用者想做產業背景研究，而不是特定公司法說。

## Functional tests

### Test 1: 單場國際法說會
- Given:
  - 一家公司的一場 earnings call transcript、press release 與 slides
- When:
  - 執行本 skill
- Then:
  - 先交代資料包與來源等級
  - 有拆開 prepared remarks、guidance 與 Q&A
  - 有列驗證點而不是只給結論

### Test 2: 多季比較
- Given:
  - 同一家公司連續兩季法說會資料
- When:
  - 執行本 skill
- Then:
  - 會以同口徑比較 guidance 與 Q&A 變化
  - 不會把單純措辭差異直接寫成基本面結論

### Test 3: 非官方 transcript
- Given:
  - 只有第三方 transcript 與媒體摘要
- When:
  - 執行本 skill
- Then:
  - 會明示資料限制
  - 會要求或主動搜尋官方披露來源驗證關鍵結論

### Test 4: 應拒絕即時交易判斷
- Given:
  - 使用者問法說會後今天能不能買
- When:
  - 執行本 skill
- Then:
  - 不會硬套完整法說模板
  - 會明示這不是本 skill 的責任邊界

### Test 5: 逐發言者象限拆解
- Given:
  - 一份帶有 speaker labels 的完整 transcript、press release 與 slides
- When:
  - 執行本 skill
- Then:
  - 先列出發言者清單與角色標籤
  - 會按每位 speaker 建立現在 / 短期 / 長期 x 商機 / 風險矩陣
  - 會保留關鍵數字、單位與期間
  - 會比較法人提問與公司回答是否一致或未正面回答

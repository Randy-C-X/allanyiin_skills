# OpenAI API 生圖技術指導（取代 image_gen.text2im）

本文件提供「把本次的 `final_prompt` 直接丟到 OpenAI API 生圖」的可落地做法。請依你的產品需求選擇：

- **推薦：GPT Image（`gpt-image-1.5` / `gpt-image-1` / `gpt-image-1-mini`）**：指令遵從與文字渲染通常較佳。
- **相容：DALL·E 3（`dall-e-3`）**：支援 `1792x1024`/`1024x1792`，但已公告將於 **2026-05-12** 停用（請避免新專案依賴）。

官方文件：
- OpenAI Image generation guide: https://platform.openai.com/docs/guides/image-generation
- Images API reference: https://platform.openai.com/docs/api-reference/images
- 若你本來走 Responses API，也應查同一份 Image generation guide 的最新範例，不要自行猜參數。

## A) 直接用本 skill 內建腳本（最快）

在此 skill folder 內執行：

```powershell
# 兩個提案（兩個 prompts）
python scripts/t2i_openai.py --prompt "PUT_FINAL_PROMPT_1" --prompt "PUT_FINAL_PROMPT_2" --ratio 16:9 --out-dir out --prefix proposal
```

或用 JSON 檔（內容為字串陣列）：

```powershell
python scripts/t2i_openai.py --prompt-file final_prompts.json --ratio 16:9 --out-dir out --prefix proposal
```

## 0) 安全前置（務必做）

- 不要把金鑰貼到聊天、issue、截圖或前端程式碼裡。
- 建議用環境變數：`OPENAI_API_KEY`

PowerShell（當前 session）：

```powershell
$env:OPENAI_API_KEY="YOUR_KEY"
```

## 1) 尺寸/比例對照（很重要）

本工作流 D 節點預設像素是為了「內建工具/DALL·E 3」設計；若你用 GPT Image，請改用 GPT Image 支援的 `size`：

| 需求比例 | 工作流像素（D 節點） | GPT Image `size`（請用這個） |
|---|---|---|
| 16:9 | 1792x1024 | 1536x1024 |
| 9:16 | 1024x1792 | 1024x1536 |
| 1:1 | 1024x1024 | 1024x1024 |

如果你必須維持 `1792x1024`/`1024x1792`：只能選用 `dall-e-3`（但請留意停用日）。

## 2) OpenAI Image API（GPT Image）— PowerShell 範例（最貼近本環境）

以下示範「每個提案 1 次呼叫」：你會執行兩次、各自用不同 `final_prompt`。

```powershell
# 1) 準備請求（把 prompt/size 換成你的）
$body = @{
  model  = "gpt-image-1.5"
  prompt = "PUT_FINAL_PROMPT_HERE"
  size   = "1536x1024"   # 16:9
  quality = "high"
} | ConvertTo-Json -Depth 10

# 2) 呼叫 API
$resp = Invoke-RestMethod `
  -Method Post `
  -Uri "https://api.openai.com/v1/images" `
  -Headers @{ Authorization = "Bearer $env:OPENAI_API_KEY" } `
  -ContentType "application/json" `
  -Body $body

# 3) 存檔（Image API 預設回 base64）
[IO.File]::WriteAllBytes("proposal_1.png", [Convert]::FromBase64String($resp.data[0].b64_json))
```

## 3) OpenAI Image API（GPT Image）— Python 範例

```python
import base64
from openai import OpenAI

client = OpenAI()  # reads OPENAI_API_KEY

def gen(prompt: str, size: str, out_path: str) -> None:
    r = client.images.generate(
        model="gpt-image-1.5",
        prompt=prompt,
        size=size,
        quality="high",
    )
    img_b64 = r.data[0].b64_json
    with open(out_path, "wb") as f:
        f.write(base64.b64decode(img_b64))

gen("PUT_FINAL_PROMPT_1", "1536x1024", "proposal_1.png")
gen("PUT_FINAL_PROMPT_2", "1536x1024", "proposal_2.png")
```

## 3.1) OpenAI Image API（GPT Image）— Node.js 範例

安裝：

```bash
npm i openai
```

```js
import fs from "node:fs";
import OpenAI from "openai";

const client = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });

async function gen(prompt, size, outPath) {
  const r = await client.images.generate({
    model: "gpt-image-1.5",
    prompt,
    size,
    quality: "high",
  });
  const b64 = r.data[0].b64_json;
  fs.writeFileSync(outPath, Buffer.from(b64, "base64"));
}

await gen("PUT_FINAL_PROMPT_1", "1536x1024", "proposal_1.png");
await gen("PUT_FINAL_PROMPT_2", "1536x1024", "proposal_2.png");
```

## 4) DALL·E 3（相容用；不建議新案）

- 適合：你堅持沿用 `1792x1024`/`1024x1792` 像素，且能接受 2026-05-12 後要遷移。

PowerShell（示意）：

```powershell
$body = @{
  model  = "dall-e-3"
  prompt = "PUT_FINAL_PROMPT_HERE"
  size   = "1792x1024"
  quality = "hd"
} | ConvertTo-Json -Depth 10

$resp = Invoke-RestMethod `
  -Method Post `
  -Uri "https://api.openai.com/v1/images" `
  -Headers @{ Authorization = "Bearer $env:OPENAI_API_KEY" } `
  -ContentType "application/json" `
  -Body $body
```

## 5) 常見錯誤排查

- 400 size 不支援：確認你用的是 GPT Image 還是 DALL·E；兩者支援的 `size` 不同。
- 生成偏黃/黯淡：在 `final_prompt` 中加入「neutral whites / accurate color temperature / avoid yellow cast / bright but not overexposed」等描述。
- 侵權/敏感詞彙被拒：把具名 IP/品牌/角色改寫成「視覺風格描述」，保留可視覺化特徵但不點名。

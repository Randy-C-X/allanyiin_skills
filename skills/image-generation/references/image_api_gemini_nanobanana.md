# Google Gemini 圖片生成模型（Nano Banana 系列）API 生圖技術指導

說明：
- 「Nano Banana」常被拿來泛指 Gemini 的圖片生成模型；**官方 API 名稱仍是 Gemini API**。
- 目前可依需求選用 `gemini-3.1-flash-image-preview`、`gemini-3-pro-image-preview`，或其他官方仍支援的圖片模型。
- 本文件提供「把本次 `final_prompt` 用 Gemini API 生成圖片」的做法（Python 範例為主）。

官方文件：
- Gemini API image generation: https://ai.google.dev/gemini-api/docs/image-generation
- Gemini 3.1 Flash Image model card: https://deepmind.google/models/model-cards/gemini-3-1-flash-image/
- Gemini 3 Pro Image Preview model card: https://deepmind.google/models/model-cards/gemini-3-pro-image-preview/
- Get API key: https://ai.google.dev/gemini-api/docs/api-key

## A) 直接用本 skill 內建腳本（最快）

在此 skill folder 內執行：

```powershell
python scripts/t2i_gemini_nanobanana.py --prompt "PUT_FINAL_PROMPT_1" --prompt "PUT_FINAL_PROMPT_2" --ratio 16:9 --image-size 2K --out-dir out --prefix proposal
```

或用 JSON 檔（內容為字串陣列）：

```powershell
python scripts/t2i_gemini_nanobanana.py --prompt-file final_prompts.json --ratio 16:9 --image-size 2K --out-dir out --prefix proposal
```

## 0) 取得 API Key 與安全前置

- 不要把金鑰貼到聊天、issue 或前端。
- 建議用環境變數：`GEMINI_API_KEY`

PowerShell：

```powershell
$env:GEMINI_API_KEY="YOUR_KEY"
```

## 1) 尺寸/比例（Gemini 的表達方式）

Gemini 生圖通常使用：
- `aspect_ratio`: `16:9` / `9:16` / `1:1`
- `image_size`: `1K` / `2K` / `4K`

建議對照（可依專案需求調整）：
- `16:9`：`image_size="2K"`
- `9:16`：`image_size="2K"`
- `1:1`：`image_size="1K"` 或 `2K`

## 2) Python（google-genai）最小可用範例

安裝：

```bash
pip install google-genai
```

生成單張圖：

```python
import os
from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

def gen_one(
    prompt: str,
    aspect_ratio: str,
    image_size: str,
    out_path: str,
    model: str = "gemini-3.1-flash-image-preview",
) -> None:
    resp = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_modalities=["TEXT", "IMAGE"],
            image_config=types.ImageConfig(
                aspect_ratio=aspect_ratio,
                image_size=image_size,
            ),
        ),
    )

    # 回傳可能含多個 parts；把第一個圖片 part 存檔
    for part in resp.candidates[0].content.parts:
        if getattr(part, "inline_data", None) and getattr(part.inline_data, "mime_type", "").startswith("image/"):
            img = part.inline_data.data  # bytes
            with open(out_path, "wb") as f:
                f.write(img)
            return

    raise RuntimeError("No image returned")

gen_one("PUT_FINAL_PROMPT_1", "16:9", "2K", "proposal_1.png")
gen_one("PUT_FINAL_PROMPT_2", "16:9", "2K", "proposal_2.png")
```

## 3) 兩個提案＝兩次呼叫（強制）

本工作流要求「每個提案一張獨立圖片」，因此：
- `final_prompt_1` → 呼叫一次 → `proposal_1.png`
- `final_prompt_2` → 再呼叫一次 → `proposal_2.png`

禁止把兩個提案合併在同一個 prompt 要求一次出兩張（容易失控，且違反流程規範）。

## 4) 常見錯誤排查

- 401/403：確認 `GEMINI_API_KEY` 是否正確、是否有啟用對應服務。
- 沒拿到圖片：確認 `response_modalities` 包含 `IMAGE`，且用的是支援生圖的 model。
- 模型被下線或地區不可用：先查官方 image generation 文件與 model card，再切到仍支援的圖片模型。
- 顏色偏黃/黯淡：在 `final_prompt` 增加「neutral whites / accurate color temperature / avoid yellow cast / bright but not overexposed」等描述。
- 被拒或出現敏感/侵權：把具名 IP/品牌/角色改寫成「視覺風格描述」，保留外觀特徵但不點名。

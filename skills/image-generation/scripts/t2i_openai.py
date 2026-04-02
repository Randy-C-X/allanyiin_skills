#!/usr/bin/env python3
"""
Text-to-image via OpenAI Images API.

Prereqs:
  - Python 3.9+
  - Set env var: OPENAI_API_KEY
  - Option A (recommended): pip install openai
  - Option B (fallback): uses stdlib HTTPS request (no extra deps)

Examples:
  python scripts/t2i_openai.py --prompt "..." --ratio 16:9 --out-dir out
  python scripts/t2i_openai.py --prompt "p1" --prompt "p2" --ratio 16:9 --prefix proposal

Notes:
  - Default model is gpt-image-1.5.
  - For GPT Image models, 16:9 maps to size 1536x1024 (not 1792x1024).
  - For dall-e-3, 16:9 supports 1792x1024, but OpenAI has announced a 2026-05-12 deprecation.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Iterable


GPT_IMAGE_SIZE_BY_RATIO = {"16:9": "1536x1024", "9:16": "1024x1536", "1:1": "1024x1024"}
DALLE3_SIZE_BY_RATIO = {"16:9": "1792x1024", "9:16": "1024x1792", "1:1": "1024x1024"}


def _eprint(msg: str) -> None:
    print(msg, file=sys.stderr)


def _iter_prompts(args: argparse.Namespace) -> list[str]:
    prompts: list[str] = []
    if args.prompt:
        prompts.extend(args.prompt)

    if args.prompt_file:
        p = Path(args.prompt_file)
        text = p.read_text(encoding="utf-8")
        if p.suffix.lower() == ".json":
            data = json.loads(text)
            if not isinstance(data, list) or not all(isinstance(x, str) for x in data):
                raise ValueError("prompt-file JSON must be a JSON array of strings")
            prompts.extend(data)
        else:
            prompts.append(text.strip("\ufeff"))

    if not prompts and not sys.stdin.isatty():
        prompts.append(sys.stdin.read().strip())

    prompts = [p for p in (x.strip() for x in prompts) if p]
    if not prompts:
        raise ValueError("No prompt provided. Use --prompt, --prompt-file, or stdin.")
    return prompts


def _pick_size(model: str, ratio: str, explicit_size: str | None) -> str:
    if explicit_size:
        return explicit_size

    ratio = ratio.strip()
    if model.strip().lower() == "dall-e-3":
        try:
            return DALLE3_SIZE_BY_RATIO[ratio]
        except KeyError as e:
            raise ValueError(f"Unsupported ratio for dall-e-3: {ratio}") from e

    try:
        return GPT_IMAGE_SIZE_BY_RATIO[ratio]
    except KeyError as e:
        raise ValueError(f"Unsupported ratio: {ratio} (use 16:9, 9:16, 1:1)") from e


def _save_b64_png(b64_json: str, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(base64.b64decode(b64_json))


def _gen_with_openai_sdk(
    *,
    model: str,
    prompt: str,
    size: str,
    quality: str | None,
) -> dict[str, Any]:
    from openai import OpenAI  # type: ignore

    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    kwargs: dict[str, Any] = {"model": model, "prompt": prompt, "size": size}
    if quality:
        kwargs["quality"] = quality
    return client.images.generate(**kwargs).model_dump()


def _gen_with_https(
    *,
    model: str,
    prompt: str,
    size: str,
    quality: str | None,
) -> dict[str, Any]:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("Missing OPENAI_API_KEY env var")

    payload: dict[str, Any] = {"model": model, "prompt": prompt, "size": size}
    if quality:
        payload["quality"] = quality

    req = urllib.request.Request(
        url="https://api.openai.com/v1/images",
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        data=json.dumps(payload).encode("utf-8"),
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code}: {body}") from e


def _default_out_path(out_dir: Path, prefix: str, idx: int) -> Path:
    return out_dir / f"{prefix}_{idx:02d}.png"


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate images from text via OpenAI Images API.")
    parser.add_argument("--prompt", action="append", help="Prompt text (repeatable for multiple images).")
    parser.add_argument("--prompt-file", help="Path to a UTF-8 text file (single prompt) or .json list of prompts.")
    parser.add_argument("--model", default="gpt-image-1.5", help="e.g., gpt-image-1.5, gpt-image-1, dall-e-3")
    parser.add_argument("--ratio", default="16:9", choices=["16:9", "9:16", "1:1"], help="Aspect ratio preset.")
    parser.add_argument("--size", help="Override size (e.g., 1536x1024).")
    parser.add_argument("--quality", help="Model-dependent quality (e.g., low/medium/high).")
    parser.add_argument("--out-dir", default="out", help="Output directory.")
    parser.add_argument("--prefix", default="proposal", help="Output filename prefix.")
    parser.add_argument("--force-https", action="store_true", help="Use stdlib HTTPS instead of the openai SDK.")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        prompts = _iter_prompts(args)
        size = _pick_size(args.model, args.ratio, args.size)
        out_dir = Path(args.out_dir)

        use_sdk = not args.force_https
        for i, prompt in enumerate(prompts, start=1):
            if use_sdk:
                try:
                    result = _gen_with_openai_sdk(model=args.model, prompt=prompt, size=size, quality=args.quality)
                except ModuleNotFoundError:
                    _eprint("openai SDK not installed; falling back to HTTPS. Install with: pip install openai")
                    use_sdk = False
                    result = _gen_with_https(model=args.model, prompt=prompt, size=size, quality=args.quality)
            else:
                result = _gen_with_https(model=args.model, prompt=prompt, size=size, quality=args.quality)

            b64_json = result["data"][0].get("b64_json")
            if not b64_json:
                raise RuntimeError("No b64_json returned. Check API response_format/settings.")

            out_path = _default_out_path(out_dir, args.prefix, i)
            _save_b64_png(b64_json, out_path)
            print(str(out_path.resolve()))

        return 0
    except Exception as e:
        _eprint(f"❌ {e}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""
Text-to-image via Google Gemini image generation models (often nicknamed "Nano Banana").

Prereqs:
  - Python 3.9+
  - Set env var: GEMINI_API_KEY
  - pip install google-genai

Examples:
  python scripts/t2i_gemini_nanobanana.py --prompt "..." --ratio 16:9 --image-size 2K --out-dir out
  python scripts/t2i_gemini_nanobanana.py --prompt "p1" --prompt "p2" --ratio 16:9 --prefix proposal

Notes:
  - Default model is gemini-3.1-flash-image-preview.
  - Gemini expresses size via aspect_ratio (16:9/9:16/1:1) + image_size (1K/2K/4K).
  - One proposal = one API call. Use two prompts for two proposals.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Iterable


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


def _default_out_path(out_dir: Path, prefix: str, idx: int, ext: str) -> Path:
    return out_dir / f"{prefix}_{idx:02d}.{ext}"


def _ext_from_mime(mime_type: str | None) -> str:
    if not mime_type:
        return "png"
    mime_type = mime_type.lower().strip()
    if mime_type == "image/jpeg":
        return "jpg"
    if mime_type == "image/webp":
        return "webp"
    return "png"


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate images from text via Gemini API.")
    parser.add_argument("--prompt", action="append", help="Prompt text (repeatable for multiple images).")
    parser.add_argument("--prompt-file", help="Path to a UTF-8 text file (single prompt) or .json list of prompts.")
    parser.add_argument("--model", default="gemini-3.1-flash-image-preview", help="Gemini image-capable model.")
    parser.add_argument("--ratio", default="16:9", choices=["16:9", "9:16", "1:1"], help="Aspect ratio.")
    parser.add_argument("--image-size", default="2K", choices=["1K", "2K", "4K"], help="Resolution preset.")
    parser.add_argument("--out-dir", default="out", help="Output directory.")
    parser.add_argument("--prefix", default="proposal", help="Output filename prefix.")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("Missing GEMINI_API_KEY env var")

        try:
            from google import genai  # type: ignore
            from google.genai import types  # type: ignore
        except ModuleNotFoundError as e:
            raise RuntimeError("Missing dependency. Install with: pip install google-genai") from e

        client = genai.Client(api_key=api_key)
        prompts = _iter_prompts(args)
        out_dir = Path(args.out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)

        for i, prompt in enumerate(prompts, start=1):
            resp = client.models.generate_content(
                model=args.model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_modalities=["TEXT", "IMAGE"],
                    image_config=types.ImageConfig(
                        aspect_ratio=args.ratio,
                        image_size=args.image_size,
                    ),
                ),
            )

            saved = False
            for part in resp.candidates[0].content.parts:
                inline = getattr(part, "inline_data", None)
                if not inline:
                    continue
                mime = getattr(inline, "mime_type", None)
                if not (mime and str(mime).startswith("image/")):
                    continue
                data = getattr(inline, "data", None)
                if not data:
                    continue

                ext = _ext_from_mime(str(mime))
                out_path = _default_out_path(out_dir, args.prefix, i, ext)
                Path(out_path).write_bytes(data)
                print(str(out_path.resolve()))
                saved = True
                break

            if not saved:
                raise RuntimeError("No image returned in response parts")

        return 0
    except Exception as e:
        _eprint(f"❌ {e}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

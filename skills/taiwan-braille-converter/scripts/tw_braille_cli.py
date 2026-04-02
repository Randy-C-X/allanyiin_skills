#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from tw_braille_core import (
    braille_to_best_zhuyin,
    braille_to_zhuyin_candidates,
    explain_forward,
    text_to_braille,
    zhuyin_list_to_chinese_candidates,
)


def main() -> int:
    ap = argparse.ArgumentParser(description="Taiwan braille CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)

    fwd = sub.add_parser("forward")
    fwd.add_argument("--text", required=True)
    fwd.add_argument("--json", action="store_true")

    rev = sub.add_parser("reverse")
    rev.add_argument("--braille", required=True)
    rev.add_argument("--json", action="store_true")

    args = ap.parse_args()

    if args.cmd == "forward":
        expl = explain_forward(args.text)
        braille = text_to_braille(args.text)
        payload = {"text": args.text, "items": expl, "braille": braille}
        if args.json:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        else:
            print(f"原文: {args.text}")
            for item in expl:
                print(f"{item['char']} -> {item['zhuyin']} -> {item['braille']}")
            print(f"最終點字: {braille}")
        return 0

    if args.cmd == "reverse":
        zhuyin_candidates = braille_to_zhuyin_candidates(args.braille)
        best = braille_to_best_zhuyin(args.braille)
        chinese_candidates = zhuyin_list_to_chinese_candidates(best)
        payload = {
            "braille": args.braille,
            "zhuyin_candidates": zhuyin_candidates,
            "best_zhuyin": best,
            "chinese_candidates": chinese_candidates,
        }
        if args.json:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        else:
            print(f"原始點字: {args.braille}")
            print("最佳注音:", " ".join(best))
            print("中文候選:")
            for idx, row in enumerate(chinese_candidates, start=1):
                print(f"  {idx}. {', '.join(row) if row else '[無候選]'}")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())

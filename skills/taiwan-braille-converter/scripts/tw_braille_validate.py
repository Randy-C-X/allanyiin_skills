#!/usr/bin/env python3
from __future__ import annotations

from tw_braille_core import (
    braille_to_best_zhuyin,
    text_to_braille,
    zhuyin_syllable_to_braille,
)


def main() -> int:
    checks = []
    checks.append((zhuyin_syllable_to_braille("ㄖㄣˊ") == "⠛⠥⠂", "ㄖㄣˊ -> ⠛⠥⠂"))
    checks.append((zhuyin_syllable_to_braille("ㄕㄥ") == "⠊⠵⠄", "ㄕㄥ -> ⠊⠵⠄"))
    checks.append((text_to_braille("人人生而自由") == "⠛⠥⠂ ⠛⠥⠂ ⠊⠵⠄ ⠱⠂ ⠓⠱⠐ ⠎⠂", "phrase forward"))
    checks.append((braille_to_best_zhuyin("⠛⠥⠂") == ["ㄖㄣˊ"], "reverse best zhuyin"))

    failed = [name for ok, name in checks if not ok]
    if failed:
        print("FAILED")
        for name in failed:
            print(name)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

# Taiwan Mandarin braille core mapping tables
INITIALS: Dict[str, str] = {
    "ㄅ": "⠕", "ㄆ": "⠏", "ㄇ": "⠍", "ㄈ": "⠟",
    "ㄉ": "⠙", "ㄊ": "⠋", "ㄋ": "⠝", "ㄌ": "⠉",
    "ㄍ": "⠅", "ㄎ": "⠇", "ㄏ": "⠗",
    "ㄐ": "⠅", "ㄑ": "⠚", "ㄒ": "⠑",
    "ㄓ": "⠁", "ㄔ": "⠃", "ㄕ": "⠊", "ㄖ": "⠛",
    "ㄗ": "⠓", "ㄘ": "⠚", "ㄙ": "⠑",
}

FINALS: Dict[str, str] = {
    "ㄚ": "⠜", "ㄛ": "⠣", "ㄜ": "⠮", "ㄝ": "⠢",
    "ㄞ": "⠺", "ㄟ": "⠴", "ㄠ": "⠩", "ㄡ": "⠷",
    "ㄢ": "⠧", "ㄣ": "⠥", "ㄤ": "⠭", "ㄥ": "⠵", "ㄦ": "⠱", "ㄭ": "⠱",
    "ㄧ": "⠡", "ㄨ": "⠌", "ㄩ": "⠳",
    "ㄧㄚ": "⠾", "ㄧㄛ": "⠴", "ㄧㄝ": "⠬", "ㄧㄞ": "⠢",
    "ㄧㄠ": "⠪", "ㄧㄡ": "⠎", "ㄧㄢ": "⠞", "ㄧㄣ": "⠹", "ㄧㄤ": "⠨", "ㄧㄥ": "⠽",
    "ㄨㄚ": "⠔", "ㄨㄛ": "⠒", "ㄨㄞ": "⠶", "ㄨㄟ": "⠫", "ㄨㄢ": "⠻", "ㄨㄣ": "⠿", "ㄨㄤ": "⠸", "ㄨㄥ": "⠯",
    "ㄩㄝ": "⠦", "ㄩㄢ": "⠘", "ㄩㄣ": "⠲", "ㄩㄥ": "⠖",
}

TONES: Dict[str, str] = {"1": "⠄", "2": "⠂", "3": "⠈", "4": "⠐", "0": "⠁", "5": "⠁"}
TONE_MARK_TO_NUM: Dict[str, str] = {"ˉ": "1", "ˊ": "2", "ˇ": "3", "ˋ": "4", "˙": "0"}
TONE_NUM_TO_MARK: Dict[str, str] = {"1": "ˉ", "2": "ˊ", "3": "ˇ", "4": "ˋ", "0": "˙"}

REVERSE_INITIALS: Dict[str, List[str]] = {}
for k, v in INITIALS.items():
    REVERSE_INITIALS.setdefault(v, []).append(k)

REVERSE_FINALS: Dict[str, List[str]] = {}
for k, v in FINALS.items():
    REVERSE_FINALS.setdefault(v, []).append(k)

REVERSE_TONES: Dict[str, str] = {v: k for k, v in TONES.items()}

ZHUYIN_INITIALS = tuple(["ㄓ", "ㄔ", "ㄕ", "ㄖ", "ㄗ", "ㄘ", "ㄙ", "ㄅ", "ㄆ", "ㄇ", "ㄈ", "ㄉ", "ㄊ", "ㄋ", "ㄌ", "ㄍ", "ㄎ", "ㄏ", "ㄐ", "ㄑ", "ㄒ"])
ZHUYIN_FINALS_DESC = sorted(FINALS.keys(), key=len, reverse=True)

# Seed lexicon for demonstration and deterministic examples.
# Real production use should externalize and expand this dictionary.
PHRASE_TO_ZHUYIN: Dict[str, List[str]] = {
    "人人生而自由": ["ㄖㄣˊ", "ㄖㄣˊ", "ㄕㄥ", "ㄦˊ", "ㄗˋ", "ㄧㄡˊ"],
}
CHAR_TO_ZHUYIN: Dict[str, str] = {
    "人": "ㄖㄣˊ",
    "生": "ㄕㄥ",
    "而": "ㄦˊ",
    "自": "ㄗˋ",
    "由": "ㄧㄡˊ",
    "仁": "ㄖㄣˊ",
    "聲": "ㄕㄥ",
    "升": "ㄕㄥ",
    "油": "ㄧㄡˊ",
    "游": "ㄧㄡˊ",
    "猶": "ㄧㄡˊ",
}

ZHUYIN_TO_CHARS: Dict[str, List[str]] = {}
for ch, zy in CHAR_TO_ZHUYIN.items():
    ZHUYIN_TO_CHARS.setdefault(zy, []).append(ch)

@dataclass
class Syllable:
    initial: Optional[str]
    final: str
    tone: str

    @property
    def zhuyin(self) -> str:
        return f"{self.initial or ''}{self.final}{TONE_NUM_TO_MARK.get(self.tone, '')}"


def normalize_tone_marker(zhuyin: str) -> Tuple[str, str]:
    tone = "1"
    core = zhuyin
    for mark, num in TONE_MARK_TO_NUM.items():
        if mark in zhuyin:
            core = zhuyin.replace(mark, "")
            tone = num
            break
    return core, tone


def parse_zhuyin_syllable(zhuyin: str) -> Syllable:
    core, tone = normalize_tone_marker(zhuyin)
    initial = None
    rest = core

    for cand in ZHUYIN_INITIALS:
        if rest.startswith(cand):
            initial = cand
            rest = rest[len(cand):]
            break

    if not rest:
        if initial in {"ㄓ", "ㄔ", "ㄕ", "ㄖ", "ㄗ", "ㄘ", "ㄙ"}:
            return Syllable(initial=initial, final="ㄭ", tone=tone)
        raise ValueError(f"Unsupported zhuyin syllable without final: {zhuyin}")

    for cand in ZHUYIN_FINALS_DESC:
        if rest == cand:
            return Syllable(initial=initial, final=cand, tone=tone)

    raise ValueError(f"Unsupported zhuyin final in syllable: {zhuyin}")


def zhuyin_syllable_to_braille(zhuyin: str) -> str:
    syl = parse_zhuyin_syllable(zhuyin)
    pieces: List[str] = []
    if syl.initial:
        pieces.append(INITIALS[syl.initial])
    pieces.append(FINALS[syl.final])
    pieces.append(TONES[syl.tone])
    return "".join(pieces)


def segment_text(text: str) -> List[str]:
    if text in PHRASE_TO_ZHUYIN:
        return list(text)
    return list(text)


def chinese_text_to_zhuyin_list(text: str) -> List[str]:
    if text in PHRASE_TO_ZHUYIN:
        return PHRASE_TO_ZHUYIN[text]
    out: List[str] = []
    for ch in segment_text(text):
        if ch.isspace():
            continue
        if ch not in CHAR_TO_ZHUYIN:
            raise KeyError(f"No zhuyin entry for character: {ch}")
        out.append(CHAR_TO_ZHUYIN[ch])
    return out


def text_to_braille(text: str, spaced: bool = True) -> str:
    zhuyin_list = chinese_text_to_zhuyin_list(text)
    cells = [zhuyin_syllable_to_braille(z) for z in zhuyin_list]
    return " ".join(cells) if spaced else "".join(cells)


def braille_cell_to_zhuyin_candidates(cell: str) -> List[str]:
    if not cell:
        return []
    tone_cell = cell[-1]
    tone = REVERSE_TONES.get(tone_cell)
    if tone is None:
        raise ValueError(f"Cell missing valid tone marker: {cell}")
    body = cell[:-1]

    candidates: List[str] = []
    # zero initial
    finals = REVERSE_FINALS.get(body, [])
    for final in finals:
        candidates.append(f"{final}{TONE_NUM_TO_MARK[tone]}")

    # initial + final
    for init_cell, initials in REVERSE_INITIALS.items():
        if body.startswith(init_cell):
            final_cell = body[len(init_cell):]
            if not final_cell:
                continue
            if final_cell in REVERSE_FINALS:
                for ini in initials:
                    for fin in REVERSE_FINALS[final_cell]:
                        candidates.append(f"{ini}{fin}{TONE_NUM_TO_MARK[tone]}")

    # de-duplicate preserving order
    seen = set()
    ordered: List[str] = []
    for c in candidates:
        if c not in seen:
            seen.add(c)
            ordered.append(c)
    return ordered


def braille_to_zhuyin_candidates(braille: str) -> List[List[str]]:
    return [braille_cell_to_zhuyin_candidates(cell) for cell in braille.split() if cell.strip()]


def braille_to_best_zhuyin(braille: str) -> List[str]:
    best: List[str] = []
    for cands in braille_to_zhuyin_candidates(braille):
        if not cands:
            raise ValueError("No zhuyin candidate found")
        best.append(cands[0])
    return best


def zhuyin_list_to_chinese_candidates(zhuyin_list: List[str]) -> List[List[str]]:
    return [ZHUYIN_TO_CHARS.get(z, []) for z in zhuyin_list]


def explain_forward(text: str) -> List[dict]:
    chars = [ch for ch in text if not ch.isspace()]
    zhuyin_list = chinese_text_to_zhuyin_list(text)
    explanation = []
    for ch, zy in zip(chars, zhuyin_list):
        syl = parse_zhuyin_syllable(zy)
        braille = zhuyin_syllable_to_braille(zy)
        explanation.append({
            "char": ch,
            "zhuyin": zy,
            "initial": syl.initial,
            "final": syl.final,
            "tone": syl.tone,
            "braille": braille,
        })
    return explanation

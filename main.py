"""Deterministic single-word self-portrait selector for One Word From Your Ex."""

from __future__ import annotations

import os
from pathlib import Path


EX_WORDS: tuple[dict[str, object], ...] = (
    {
        "word": "Exhausting",
        "ex_realism": 10,
        "laugh_factor": 10,
        "honest_sting": 10,
        "instant_clarity": 10,
        "relatability": 10,
    },
    {
        "word": "Oblivious",
        "ex_realism": 9,
        "laugh_factor": 9,
        "honest_sting": 9,
        "instant_clarity": 10,
        "relatability": 9,
    },
    {
        "word": "Underwhelming",
        "ex_realism": 8,
        "laugh_factor": 9,
        "honest_sting": 8,
        "instant_clarity": 9,
        "relatability": 8,
    },
)


def pick_ex_word() -> str:
    ranked = sorted(
        EX_WORDS,
        key=lambda c: (
            int(c["ex_realism"]) * 3
            + int(c["laugh_factor"]) * 3
            + int(c["honest_sting"]) * 2
            + int(c["instant_clarity"]) * 2
            + int(c["relatability"]),
            -len(str(c["word"])),
        ),
        reverse=True,
    )
    word = str(ranked[0]["word"]).strip()
    raw = word.encode("utf-8")
    if not (1 <= len(raw) <= 24) or any(ch.isspace() for ch in word):
        raise ValueError(f"Invalid ex word for gate: {word!r}")
    return word


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    word = pick_ex_word()
    (out_dir / "entry.txt").write_text(word, encoding="utf-8")


if __name__ == "__main__":
    main()

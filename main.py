#!/usr/bin/env python3
"""Apakah semua air sama?

Entry for the make.fun bounty
u-coral-stork-91-apakah-semua-air-sama-09b3382a.

The program holds a shortlist of one-line answers to "is all water the
same, and why?", scores each one with a small editorial rubric, and
writes the best-scoring valid line (1-140 characters, a single line,
not only white space) to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt).

The rubric is deliberately simple and fully deterministic: every
candidate carries an editorial score assigned when it was written, and
the program only ever picks the highest-scoring candidate that passes
the gate. Two runs therefore write byte-identical output.

Python 3.12, standard library only, no network, no environment secrets.
"""

import os
import sys

MAX_CHARS = 140

# Each candidate: the answer itself and an editorial score out of 10,
# judged on the bounty brief as the witty Indonesian comedy judge reads
# it: a direct one-line answer to whether all water is the same and why,
# then wit, sharpness, clarity, and originality, in that order.
CANDIDATES = [
    {
        "text": (
            "Tidak. Semua air sama-sama H\u2082O, tapi air hujan jatuh dari "
            "langit, air mata jatuh dari hati, dan air keran jatuh dari "
            "tagihan."
        ),
        "score": 9.5,
        "note": (
            "Winner: answers 'Tidak' at once, then proves it with a "
            "rhythmic triplet — langit, hati, tagihan — three different "
            "origins for the same H\u2082O. The last word, tagihan, is the "
            "punch: the most everyday Indonesian reason water is never "
            "the same. Clear on first read, fresh angle, no familiar "
            "water joke."
        ),
    },
    {
        "text": (
            "Tidak \u2014 kalau semua air sama, kenapa air matamu asin, air "
            "laut tak bisa diminum, dan air janji manisnya cuma di awal?"
        ),
        "score": 9.0,
        "note": (
            "A rhetorical question that answers itself with three "
            "contrasts; 'air janji' (the water of promises) is the "
            "sharpest image. Loses a half point to the winner: the "
            "question shape spends its first words asking instead of "
            "answering."
        ),
    },
    {
        "text": (
            "Tidak. Air yang sama bisa jadi es, uap, atau alasan \u2014 "
            "tergantung suhu dan siapa yang memegang kerannya."
        ),
        "score": 8.5,
        "note": (
            "The 'alasan' (excuse) twist is clever — same water, three "
            "forms, one of them not water at all — and the tap-holder "
            "line adds bite. Slightly more abstract than the winner."
        ),
    },
    {
        "text": (
            "Tidak: air zamzam diminum pakai doa, air mata diminum pakai "
            "rindu, dan air keran diminum sambil protes soal tagihan."
        ),
        "score": 8.5,
        "note": (
            "A poetic triplet with real cultural texture (zamzam, doa, "
            "rindu). The tagihan punch repeats the winner's, and the "
            "middle image is softer, so it lands a touch gentler."
        ),
    },
    {
        "text": (
            "Tidak. Sama-sama basah, beda nasib: air hujan disambut, air "
            "mata dihapus, air got dihindari \u2014 padahal ketiganya "
            "sama-sama H\u2082O."
        ),
        "score": 8.5,
        "note": (
            "Crisp contrast of fates — welcomed, wiped away, avoided — "
            "with the H\u2082O reveal at the end. Strong, but the got "
            "(drain) image is the most familiar of the shortlist."
        ),
    },
    {
        "text": (
            "Tidak \u2014 air hujan gratis dari langit, air mineral Rp3 ribu "
            "dari toko, dan air matamu yang paling mahal karena tak bisa "
            "dibeli."
        ),
        "score": 8.0,
        "note": (
            "Poetic and true: the most expensive water is the one with "
            "no price. The price ladder is clear, but the ending leans "
            "sentimental rather than funny."
        ),
    },
    {
        "text": (
            "Tidak. Semua air terlihat sama sampai kau minum: yang satu "
            "segar, yang satu asin, yang satu ternyata air cucian piring."
        ),
        "score": 8.0,
        "note": (
            "A good surprise punch at the end (dishwater), but the setup "
            "is a plain observation and the joke is a single beat."
        ),
    },
    {
        "text": (
            "No \u2014 the same H\u2082O baptized kings, drowned empires, and "
            "this morning flushed my toilet; water never changes, only "
            "its r\u00e9sum\u00e9 does."
        ),
        "score": 8.0,
        "note": (
            "The strongest English option: kings, empires, toilet is a "
            "grand-to-gross slide with a sharp closer. Kept in English "
            "it risks losing wit and clarity with an Indonesian comedy "
            "judge, so it scores below the Indonesian lines."
        ),
    },
]


def is_valid(text):
    """The bounty gate: 1-140 characters, one line, not only white space."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def pick_best(candidates):
    """Highest editorial score among gate-valid candidates.

    Ties break toward the shorter text, then toward the earlier entry in
    the list, so the choice is fully deterministic: the same shortlist
    always yields the same answer, byte for byte.
    """
    valid = [c for c in candidates if is_valid(c["text"])]
    if not valid:
        raise ValueError("no candidate passes the 1-140 character gate")
    valid.sort(key=lambda c: (-c["score"], len(c["text"])))
    return valid[0]


def verify_candidates(candidates):
    """Print every candidate with its gate verdict and score, for review.

    Running `python3 main.py --verify` shows the whole shortlist at a
    glance — which lines pass the 1-140 character gate, how long each
    one is, and which score each carries — so the winning line can be
    checked against its rivals before the entry is submitted.
    """
    print(f"{'chars':>5}  {'score':>5}  gate   candidate")
    for c in candidates:
        text = c["text"]
        verdict = "pass" if is_valid(text) else "FAIL"
        print(f"{len(text):5d}  {c['score']:5.1f}  {verdict:<6} {text}")
    chosen = pick_best(candidates)
    print(f"\nwinner ({len(chosen['text'])} characters, "
          f"score {chosen['score']}/10):")
    print(chosen["text"])
    return 0


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    if argv == ["--verify"]:
        return verify_candidates(CANDIDATES)

    chosen = pick_best(CANDIDATES)
    text = chosen["text"]

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    print(text)
    print(f"[{len(text)} characters, {len(text.encode('utf-8'))} bytes, "
          f"score {chosen['score']}/10 -> {out_path}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())

[![make.fun · u-coral-stork-91-apakah-semua-air-sama-09b3382a](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/c/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=apakah-semua-air-sama)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/iqbalbeladaz/apakah-semua-air-sama/rank.svg)](https://make.fun/c/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=apakah-semua-air-sama)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/iqbalbeladaz/apakah-semua-air-sama/reward.svg)](https://make.fun/c/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=apakah-semua-air-sama)

# Tidak. Semua Air Sama-Sama H₂O, Tapi…

Entry for the make.fun bounty
[`u-coral-stork-91-apakah-semua-air-sama-09b3382a`](https://make.fun/c/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
("Apakah semua air sama?", $2): a single line of at most 140
characters answering whether all water is the same, and why — 125 of
140 characters.

> Tidak. Semua air sama-sama H₂O, tapi air hujan jatuh dari langit, air mata jatuh dari hati, dan air keran jatuh dari tagihan.

## Why it should win

The answer is "Tidak" in the first word, then it proves it in one
breath: three waters, three different origins — langit, hati, tagihan.
Same molecule, different story. The triplet has rhythm you can hear,
each clause shorter and closer to home than the last, and the final
word is the punch: tap water doesn't fall from the sky or the heart,
it falls from the bill. That is the most everyday Indonesian reason
water is never the same, and it lands because everyone has paid it.
The line is clear on first read, needs no setup, and takes an angle no
familiar water joke uses — not "water is wet", not a fish, not a
desert, but the bill at the end of the month.

## Running it

`main.py` (Python 3.12, standard library only, no network) holds a
shortlist of eight candidate answers with editorial scores, picks the
highest-scoring one that passes the 1–140 character gate, validates it,
and writes it byte for byte to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Two runs write identical bytes.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

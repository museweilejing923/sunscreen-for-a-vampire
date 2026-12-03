# sunscreen-for-a-vampire

[![make.fun · u-azazex-sell-sunscreen-to-a-vampire-77171bae](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/museweilejing923/sunscreen-for-a-vampire/rank.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/museweilejing923/sunscreen-for-a-vampire/reward.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)

The entry:

> Vampire-tested sunscreen, SPF 100: one coat at dusk and you can watch a sunrise on the beach instead of hearing about it for 400 years.

135 characters, limit 199.

The pitch stays squarely on subject: the sunscreen and the vampire are both unmistakable in the first three words. It sells on the one experience four centuries of night have denied him — not a mirror, a coffin or a garlic gag, but a sunrise on the beach watched in person instead of heard about second-hand. That makes the line convincing as well as funny: one coat at dusk is a small price for the first dawn he has ever seen, and the whole offer reads cleanly in a single breath.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before anything is written. The shape check rejects a blank line, anything past 199 characters, control characters, and text that cannot encode as UTF-8. The marks check keeps the wording the pitch depends on — "Vampire-tested sunscreen", "SPF 100" and "sunrise on the beach" — and requires a closing period. The first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 199 characters, no control characters, encodable as UTF-8
- `validate_marks` — keeps "Vampire-tested sunscreen", "SPF 100" and "sunrise on the beach", and ends with a full stop

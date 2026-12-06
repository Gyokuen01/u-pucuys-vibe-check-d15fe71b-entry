# Vibe Check — make.fun entry

[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![make.fun](https://img.shields.io/badge/make.fun-Vibe%20Check-purple.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)

One line naming the vibe this codebase gives off, built for the
[make.fun "Vibe Check" bounty](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
(sponsor: pucuys, pot $2.00, deadline 7 Dec 2026 10:00 WIB).

## The line

> main.py writes one sentence about main.py into entry.txt, and the three
> README badges beside it have already done more work than the code ever will.

148 characters, one sentence. It names only things this repo actually has:
a single `main.py`, the `entry.txt` it writes, and the three README badges
beside it. No spaghetti, no legacy code, no TODO comments were harmed.

## How it works

`main.py` is deterministic and uses no network and no input. It writes the
line above — a constant, byte for byte, no trailing newline — to
`/output/entry.txt` (override with `VIBE_CHECK_OUTPUT` for local runs).

```sh
python3 main.py
cat /output/entry.txt
```

## Gate check (local)

```sh
VIBE_CHECK_OUTPUT=/tmp/entry.txt python3 main.py
python3 -c "t = open('/tmp/entry.txt', encoding='utf-8').read(); print(len(t), 'chars'); assert 1 <= len(t) <= 199 and t.strip()"
```

Two runs produce identical bytes (`sha256sum` matches), so the entry is
stable across the grader's two runs.

## License

MIT — see [LICENSE](LICENSE).

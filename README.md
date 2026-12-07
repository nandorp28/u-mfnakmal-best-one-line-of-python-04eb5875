# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/nandorp28/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/nandorp28/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
bounty on make.fun: one line of Python that is surprising **and** genuinely useful.

## The line

```python
print('\n'.join(f'{s/1024:.1f} KB  {d}' for s, d in sorted(((sum(p.stat().st_size for p in d.rglob('*') if p.is_file()), str(d)) for d in __import__('pathlib').Path('.').iterdir() if d.is_dir()), reverse=True)[:3]))
```

Run it in any directory and it answers the question every developer asks sooner or later —
*which folders are eating my disk?* — with a ranked top-3 report, sizes in KB:

```
2.9 KB  sub2
0.3 KB  sub1
0.0 KB  sub3
```

The trick is a recursive size-sum (`rglob('*')` + `st_size`) nested inside a `sorted()` on raw
byte counts, formatted as a report in one breath: no imports, no loops, no helper function.
Sorting happens on raw bytes (rounding only at display time), so the ranking is always correct.

## How it works

`main.py` writes exactly that one line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
with a guard asserting the gate: a single line of 1–500 characters.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

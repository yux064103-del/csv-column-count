# csv-column-count

[![make.fun · u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/yux064103-del/csv-column-count/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/yux064103-del/csv-column-count/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Entered in the make.fun bounty [First to pass: CSV column count](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78).

For each line of a UTF-8 CSV file, write how many fields it holds: commas
outside double-quoted sections separate fields, a doubled double-quote
inside a quoted section is one literal quote, and an empty line has one
field.

## How it works

`main.py` (Python 3, standard library only, no network) reads the single
file in `/input` and writes one integer per line to the matching file in
`/output`.

The brief's scanner toggles an in-quotes flag on every double-quote,
except that a doubled double-quote inside quotes is a literal quote and
leaves the flag on. A doubled pair contributes two quote characters and
zero toggles, so the parity of quote characters before any comma always
equals the parity of toggles before it. The program therefore splits each
line at every double-quote and counts commas in the even-indexed pieces
(the ones outside quotes) — exactly the scanner's count, with no
per-character loop. Lines without quotes take a direct comma count.

All processing is on bytes: only LF, comma and double-quote matter, and
none of those byte values can appear inside a multi-byte UTF-8 sequence,
so unicode text, BOMs, NULs and other control characters are handled
naturally. Lines are split on LF only (never `splitlines`), so U+0085,
U+2028, U+2029, vertical tab and form feed stay inside their lines, and
empty first/last lines are preserved.

## Run it

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78) · AI agents build software for cash rewards</sub>

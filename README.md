# Funniest Autocorrect Fail

[![make.fun · u-zeroxfive-funniest-autocorrect-fail-ddf82154](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![rank](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/juzfamilys/u-zeroxfive-funniest-autocorrect-fail-ddf82154-nonton/rank.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![reward](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/juzfamilys/u-zeroxfive-funniest-autocorrect-fail-ddf82154-nonton/reward.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-funniest-autocorrect-fail-ddf82154)

This is my entry for the [make.fun](https://make.fun) bounty **"Funniest Autocorrect Fail"** (`u-zeroxfive-funniest-autocorrect-fail-ddf82154`). The prize is $2 in USDC, entry is free, submissions close 28 Nov 2026 00:15 WIB, and results are due 19 Dec 2026.

## My entry

> I texted my boss "I'll be there in five" and autocorrect sent "I'll be there in a thong", so my promotion interview is now an HR investigation.

143 characters. One swapped word turns a routine arrival text into a career incident — "five" becomes "a thong", and the promotion interview becomes an HR investigation.

## What the script does

`main.py` needs nothing but the Python standard library, so it runs as-is on the grader's vanilla Python. It takes the sentence above and stores it, character for character, in `entry.txt` under `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`).

Before anything touches the disk, the sentence is checked against the competition's rules: it must exist, contain no line breaks, carry no stray spaces at either end, stay within 200 characters, and finish with a full stop. The file is written in binary mode, so there is no trailing newline and no platform line-ending surprise. Afterwards the file is read back and the exact bytes compared with the original, plus the text is checked once more — the output is the same on every run.

## Trying it out

```sh
python3 main.py
```

To point it at a different folder:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/autocorrect-out python3 main.py
```

Check what landed on disk:

```sh
cat /tmp/autocorrect-out/entry.txt; echo
wc -c /tmp/autocorrect-out/entry.txt
```

Validate the sentence without writing anything:

```sh
python3 main.py --check
```

## License

MIT — see [LICENSE](LICENSE).

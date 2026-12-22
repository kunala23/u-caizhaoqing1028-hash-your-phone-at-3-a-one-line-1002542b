[![make.fun bounty](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b) [![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/kunala23/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/rank.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b) [![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/kunala23/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/reward.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

# Your Phone at 3%: A One-Line Comedy Contest

An entry for the make.fun bounty of the same name: one original funny
sentence, at most 140 characters, spoken by a phone whose battery has
just hit 3% and is about to die.

The line puts the phone in a specific, instantly visual bind — its owner
is spending its last charge using it as a flashlight to hunt for the
charger, which has been under the pillow the whole time — so the twist
lands on the final words.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Pure Python standard library, no network, no dependencies. The program
validates the 1–140 character gate before writing `/output/entry.txt`
(with a local `output/entry.txt` fallback outside the grader sandbox).

## License

MIT — see [LICENSE](LICENSE).

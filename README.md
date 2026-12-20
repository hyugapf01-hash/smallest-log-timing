# Smallest Log Timing Extractor

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![Rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/hyugapf01-hash/smallest-log-timing/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![Reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/hyugapf01-hash/smallest-log-timing/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

Sums every `took=<digits>ms` value in the single `/input/<id>.in` log file and writes the exact total to `/output/<id>.out`. Python 3 standard library only: one regex findall over the whole input, summed as Python integers so 30-digit values stay exact.

Run: `python3 main.py` (reads `/input`, writes `/output`).

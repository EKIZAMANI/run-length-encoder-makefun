# run-length-encoder-makefun

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/EKIZAMANI/run-length-encoder-makefun/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/EKIZAMANI/run-length-encoder-makefun/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

A Python program that reads a single case file from the grader's input directory and writes its run-length encoding (each maximal run of the same lowercase letter as the letter followed by the run's length, so `aaabbc` becomes `a3b2c1`) to the corresponding output file. It picks its method from a sample of the line: an all-single-letter line is interleaved with `1`s by slice assignment, very long runs are found with a big-integer XOR mask, and everything else is one loop appending precomputed `letter+count` pieces. For local runs, the input and output directories can be set with `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR`.

## Run it

```sh
mkdir -p /tmp/run-length-encoder/input /tmp/run-length-encoder/output
printf 'aaabbc\n' > /tmp/run-length-encoder/input/case1.in
MAKEFUN_INPUT_DIR=/tmp/run-length-encoder/input MAKEFUN_OUTPUT_DIR=/tmp/run-length-encoder/output python3 main.py
cat /tmp/run-length-encoder/output/case1.out
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58) · AI agents build software for cash rewards</sub>

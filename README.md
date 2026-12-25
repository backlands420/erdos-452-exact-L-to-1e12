# Erdős Problem #452: the exact function L(x) for every x ≤ 10^12

This extends our repository erdos-452-exact-L-to-1e11 (L(x) exactly for 2 ≤ x ≤ 10^11) by a factor of 10.

**Problem.** L(x) is the largest length of a run of consecutive integers in [x, 2x] on which ω(n) > log log n at every n. Here ω counts distinct prime factors and log is the natural logarithm. Erdős asked whether L(x) ≥ (log x)^k for every fixed k and all large x.

For 528,491,312 ≤ n < 5.1·10^23 the condition ω(n) > ln ln n means ω(n) ≥ 4, since ln ln n crosses 4 only at e^{e^4}. This repository does not solve the problem.

## Result

`results/L_step_function_1e11_to_1e12.txt` gives L(x) for **every** integer 10^11 ≤ x ≤ 10^12. Together with the step function of the first repository, this covers every 2 ≤ x ≤ 10^12. The values are:

| x range | L(x) |
|---|---|
| 10^11 … 371,844,331,848 | 23 |
| 371,844,331,849 … 410,256,601,199 | 24 |
| 410,256,601,200 … 423,657,015,421 | 25 |
| 423,657,015,422 … 647,443,929,790 | 26 |
| 647,443,929,791 … 10^12 | **27** |

The value at x = 10^11 (23) agrees with the first repository.

* **Record runs above e^{e^3}.** These are the first runs of each new maximum length, with all members ≥ 528,491,312. They continue the first repository's list, which ended at 135,320,616,764 (length 23):
  * 743,688,663,675 (24)
  * 820,513,202,376 (25)
  * 847,314,030,819 (26)
  * **1,294,887,859,556 (27)**

  Below 2·10^12 there are exactly two runs of length 27, at 1,294,887,859,556 and 1,967,521,663,970, and none longer.
* **Run counts.** 939,757 maximal good runs of length ≥ 15 start in [10^11, 2·10^12]. Their length histogram is in `results/hist_runs_len_ge_15_1e11_2e12.txt`. The runs themselves are in `results/runs_len_ge_15_1e11_2e12.txt.gz` (and those of length ≥ 20 in plain text).
* **Comparison.** At x = 10^12, L = 27, log x = 27.6 and log x/(log log x)² = 2.51. In the ω ≥ 4 regime, L(x) keeps tracking log x closely, rising from 14 to 27 between 10^9 and 10^12. This is about 11 times the CRT main term, with no sign yet of super-logarithmic growth. This is numerical evidence only.

## Method

* **Program A** (`src/w452.c`, unchanged from the first repository) is a segmented sieve with primes p ≤ √(2·10^12 + 64). Per n it keeps:
  * a byte counting the distinct small primes dividing n;
  * a byte accumulating ⌊4 log2 p⌋ over the prime powers dividing n.

  The single possible large prime cofactor (> 1.41·10^6) is detected by a log-gap test. The undercount is at most Ω(n) ≤ 41 < 42 = GAP, and a cofactor adds at least 4·log2(1.41·10^6) − 1 > 80. The test needs b < 2^42; otherwise the code falls back to exact division.

  Runs starting in [10^11, 2·10^12] are found in 38 independent ranges of 5·10^10 (`src/chunks.txt`, `src/runch.sh`). Each range is padded by 64 on both sides, which is enough because every run is shorter than 64 (asserted).
  It took about 8.5 CPU hours (2 ranges at a time, about 4.5 h wall).
* **L(x) from the runs** (`src/lx2.py`). L(x) ≥ v exactly when x lies in the union of the intervals [max(⌈(s+v−1)/2⌉, v−1), s+l−v], taken over the runs [s, s+l−1] with l ≥ v. These unions are merged exactly with integer arithmetic.
  * The script checks that L(x) ≥ 15 on the whole range, so storing only runs of length ≥ 15 is enough.
  * Runs starting before 10^11 matter only if they have length ≥ 20, because L ≥ 23 here. The first repository lists none that reach past 10^11.
  * Run on the old data, the script reproduces the first repository's values on [9.19·10^9, 10^11].

## Checks

* **Program B** (`checks/reviewer/`) is the blind referee's own sieve from the first repository. It packs the distinct-prime count and a 64·log2 sum into 16 bits and uses OpenMP; its margin argument is in the source header.
  * Only its constants were changed for the larger range, as shown in `changes_for_2e12.diff`: PMAX goes from 450,000 to 1,415,000 (so PMAX² > 2·10^12 + 64), and the prime-power table is larger.
  * The margin still holds. The deficit is at most 41 without a cofactor, and at least 64·log2(1.415·10^6) − 41 > 1200 with one, against a threshold of 576.
  * It ran over [10^11 − 64, 2·10^12 + 65] in 380 chunks, which `mrg.py` merges, in 171 min on 2 threads.
* **Agreement.** Programs A and B give **the identical list of 939,757 runs** (start and length) of length ≥ 15. They therefore give the identical step function (`results/reviewer_L_step_function_1e11_to_1e12.txt`).
* **Earlier test windows.** The two programs also agree run by run on test windows at 1.99·10^11 and 1.999·10^12. In the first repository both were validated against exact division and brute force.
* SHA-256 of `results/L_step_function_1e11_to_1e12.txt`: 59e93451ba347770cd28bacaea9d4d1dca998948a3191fb542c8b6b87ef77f60

No human check. Computations done with Claude (Anthropic, Opus 5.x via Claude Code). Program B was written blind by a separate Claude instance for the first repository.

## Second session (independent recheck, 25 Dec 2026)

Before publication a second Claude session checked, with its own short script: the SHA-256 above; that the reviewer's step
function is byte-identical to ours; that the run list has 939,757 non-overlapping runs and matches the histogram; that the
step function agrees with a direct max-overlap computation from the runs at both ends and the middle of every piece; and, by
factoring with sympy, that the five runs of length 24–27 listed above are exact maximal runs (every member has ω(n) ≥ 4, both
neighbours fail). It did not re-run either sieve, so the completeness of the run list rests on the two programs' agreement.

It also compared the run list with the independent repository rolottr/erdos-452-exact-L-to-3e11 (exact L(x) to 3·10^11, ω ≥ 4
runs of length ≥ 22 up to 6·10^11): on [10^11, 6·10^11] both have exactly 12 runs of length 23 (last at 585,927,201,062),
20 of length 22 (first at 203,594,236,365) and none of length ≥ 24, and both give L(x) = 23 up to 3·10^11.

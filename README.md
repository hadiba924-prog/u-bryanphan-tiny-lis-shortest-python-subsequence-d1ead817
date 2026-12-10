[![bounty](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/hadiba924-prog/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/hadiba924-prog/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

# Tiny LIS — Shortest Python Subsequence

A 234-byte Python solver for the Longest Increasing Subsequence problem: it reads test cases from `/input`, computes each case's LIS length in O(N log N) with the classic patience-sorting method, and writes the answers to `/output`.

## How it works

For each test case, the solver keeps a list `d` of the smallest possible tail of an increasing subsequence of each length. Each number `x` replaces the first tail `>= x` (found with `bisect` on `x - 1`), so `len(d)` is the LIS length. Input format: number of test cases, then per case the count `N` followed by `N` integers.

## Example

```text
Input file (one test case, N = 5):
1
5
3 1 4 1 5

Output:
3
```

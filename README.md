# makefun-sliding-tile-sprint

[![make.fun · u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16](https://make.fun/badge/u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16.svg)](https://make.fun/bounty/u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16)
[![rank](https://make.fun/badge/u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16/piratedyan-02/makefun-sliding-tile-sprint/rank.svg)](https://make.fun/bounty/u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16)
[![reward](https://make.fun/badge/u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16/piratedyan-02/makefun-sliding-tile-sprint/reward.svg)](https://make.fun/bounty/u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16)

Entry for the make.fun bounty **"Sliding Tile Sprint: Exact Minimum Moves"** ($5 plus entry fees,
closes 2026-12-20 09:00 UTC / 16:00 WIB, https://make.fun/bounty/u-bryanphan-sliding-tile-sprint-exact-minimum-moves-68f17a16), by @piratedyan-02.

Exact minimum moves for a batch of up to 64 solvable 3x3 sliding puzzles: one BFS from the goal over all 181,440 reachable states (boards packed 4 bits per tile), then O(1) lookup per puzzle. Verified against the public sample (1, 2, 2), both known 31-move hardest boards, and 64 random-walk boards in ~0.35 s total including Python start.

## Run it

```sh
python3 main.py < sample.txt
```

The grader may also run `main.py` with the test in `/input/<id>.in`
and read `/output/<id>.out` (`MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR` honoured).

## Note

This bounty charges a $0.95 USDC entry fee per account, so the entry
is only worth submitting if the fee is worth the shot.

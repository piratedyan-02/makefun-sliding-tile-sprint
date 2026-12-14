"""Sliding Tile Sprint: exact minimum moves for 3x3 sliding puzzles.

Reads a batch from stdin (or /input/<id>.in when present,
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR honoured): line 1 is T
(1 <= T <= 64), then T lines of 9 space-separated integers 0..8
(0 = blank). Writes the exact minimum number of moves to reach
'1 2 3 4 5 6 7 8 0' for each puzzle, one integer per line, to
stdout (or /output/<id>.out).

Method: one breadth-first search from the goal over all 181,440
reachable states, boards packed 4 bits per tile into a single int,
then O(1) lookup per puzzle. BFS distances are exact by
construction, and a single precomputation beats per-puzzle search
for a batch of up to 64. Standard library only.
"""

import os
import sys

# Neighbour positions of the blank for each of the 9 cells.
NEIGHBOURS = (
    (1, 3), (0, 2, 4), (1, 5),
    (0, 4, 6), (1, 3, 5, 7), (2, 4, 8),
    (3, 7), (4, 6, 8), (5, 7),
)
GOAL = sum(tile << (4 * i) for i, tile in enumerate((1, 2, 3, 4, 5, 6, 7, 8, 0)))


def build_distances():
    dist = {GOAL: 0}
    queue = [(GOAL, 8, 0)]  # packed board, blank position, distance
    head = 0
    while head < len(queue):
        board, blank, d = queue[head]
        head += 1
        nd = d + 1
        blank_shift = 4 * blank
        for pos in NEIGHBOURS[blank]:
            shift = 4 * pos
            tile = (board >> shift) & 15
            moved = (board & ~(15 << shift)) | (tile << blank_shift)
            if moved not in dist:
                dist[moved] = nd
                queue.append((moved, pos, nd))
    return dist


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    count = nums[0]
    tiles = nums[1:]
    if len(tiles) < 9 * count:  # tolerate a missing count line
        count = len(nums) // 9
        tiles = nums
    dist = build_distances()
    answers = []
    for i in range(count):
        board = 0
        for j, tile in enumerate(tiles[9 * i:9 * i + 9]):
            board |= tile << (4 * j)
        answers.append(str(dist[board]))
    return ("\n".join(answers) + "\n").encode()


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(input_dir):
        names = sorted(n for n in os.listdir(input_dir) if n.endswith(".in"))
    if names:
        os.makedirs(output_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(input_dir, name), "rb") as fh:
                result = solve(fh.read())
            with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as fh:
                fh.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()

"""Minimum-cost path from the top-left to the bottom-right of a
grid, moving only right or down, built from scratch via dynamic
programming: the cheapest way to reach any cell is its own cost
plus whichever of "cheapest way to reach the cell above" or
"cheapest way to reach the cell to the left" is smaller, computed
in a single row-by-row sweep with O(cols) space rather than
O(rows * cols)."""

from __future__ import annotations

__all__ = ["min_path_sum", "min_path_sum_with_path", "GridError"]


class GridError(ValueError):
    pass


def _validate(grid: list[list[int]]) -> tuple[int, int]:
    if not grid or not grid[0]:
        raise GridError("grid must be non-empty")
    cols = len(grid[0])
    if any(len(row) != cols for row in grid):
        raise GridError("all rows must have the same length")
    return len(grid), cols


def min_path_sum(grid: list[list[int]]) -> int:
    """Returns the minimum possible sum of cell costs along a path
    from `grid[0][0]` to `grid[-1][-1]`, moving only right or down
    at each step.

    A single DP row is reused in place rather than keeping a full
    2D table: `dp[c]` after processing row `r` holds the minimum
    cost to reach `(r, c)`. The first row and first column each
    have only one possible path (straight across or straight
    down), so they are seeded by running sums rather than a min
    over two options, since there is no "above" for row 0 or "left"
    for column 0.
    """
    rows, cols = _validate(grid)

    dp = [0] * cols
    dp[0] = grid[0][0]
    for c in range(1, cols):
        dp[c] = dp[c - 1] + grid[0][c]

    for r in range(1, rows):
        dp[0] += grid[r][0]
        for c in range(1, cols):
            dp[c] = grid[r][c] + min(dp[c], dp[c - 1])

    return dp[-1]


def min_path_sum_with_path(grid: list[list[int]]) -> tuple[int, list[tuple[int, int]]]:
    """Returns the minimum path sum alongside one actual sequence
    of `(row, col)` coordinates achieving it.

    Unlike `min_path_sum`, this keeps the full 2D cost table (not
    just one row), since reconstructing an actual path requires
    being able to look back at every cell's cost after the forward
    pass completes - the O(cols)-space optimization used in
    `min_path_sum` discards exactly the information a traceback
    needs.
    """
    rows, cols = _validate(grid)

    cost = [[0] * cols for _ in range(rows)]
    cost[0][0] = grid[0][0]
    for c in range(1, cols):
        cost[0][c] = cost[0][c - 1] + grid[0][c]
    for r in range(1, rows):
        cost[r][0] = cost[r - 1][0] + grid[r][0]

    for r in range(1, rows):
        for c in range(1, cols):
            cost[r][c] = grid[r][c] + min(cost[r - 1][c], cost[r][c - 1])

    path = [(rows - 1, cols - 1)]
    r, c = rows - 1, cols - 1
    while (r, c) != (0, 0):
        if r > 0 and (c == 0 or cost[r - 1][c] <= cost[r][c - 1]):
            r -= 1
        else:
            c -= 1
        path.append((r, c))
    path.reverse()

    return cost[-1][-1], path

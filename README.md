# minimum-path-sum-grid

Minimum-cost path from the top-left to the bottom-right of a grid,
moving only right or down, built entirely from scratch via
dynamic programming.

## Decisions worth knowing

- **The cheapest way to reach any cell is its own cost plus
  whichever of "cheapest way to reach the cell above" or "cheapest
  way to reach the cell to the left" is smaller** - this is the
  entire recurrence, computed in a single row-by-row sweep.
- **`min_path_sum` reuses a single DP row in place, giving O(cols)
  space instead of O(rows · cols)** - since computing row `r`
  only ever needs row `r - 1`'s values (already in the array
  before being overwritten) and the current row's own
  left-to-right accumulation.
- **`min_path_sum_with_path` keeps the full 2D cost table instead**,
  since reconstructing an actual path requires looking back at
  every cell's cost after the forward pass completes - the
  O(cols)-space optimization in `min_path_sum` discards exactly
  the information a traceback needs, which is why two separate
  functions exist rather than one with an optional path-tracking
  flag bolted onto the space-optimized version.
- **The first row and first column are seeded by running sums**,
  not by the two-option `min`, since there is no "cell above" for
  row 0 or "cell to the left" for column 0 - each has exactly one
  possible path reaching it (straight across or straight down).

## Usage

```python
from minimum_path_sum_grid import min_path_sum, min_path_sum_with_path

grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
min_path_sum(grid)              # 7
min_path_sum_with_path(grid)    # (7, [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)])
```

## Tests

`pytest` (9 tests) plus an end-to-end demo: a warehouse-delivery-
robot routing scenario, single-row and single-column grids,
validation, and 100 random grids matched against an independent
memoized recursive reference (checking both the cost and that the
reconstructed path actually sums to it).

- `test_many_random_grids_match_a_memoized_recursive_reference` is
  the strongest available correctness check - confirming the
  space-optimized sweep's final answer, and the separately-
  reconstructed path's actual cost, both match an independent
  from-scratch recursive exploration of every path.

## Known limitations

- Movement is restricted to right and down only; this does not
  solve the more general shortest-path-on-a-grid problem (which
  would allow all four directions and typically needs Dijkstra's
  algorithm instead of this simple DP).
- `min_path_sum_with_path` returns only *one* optimal path when
  several exist with the same minimum cost (ties are broken by
  preferring "from above" when the two options are equal); it does
  not enumerate all optimal paths.

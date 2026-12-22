import functools
import random

import pytest

from minimum_path_sum_grid import GridError, min_path_sum, min_path_sum_with_path


def _brute_force(grid):
    rows, cols = len(grid), len(grid[0])

    @functools.lru_cache(maxsize=None)
    def recurse(r, c):
        if r == 0 and c == 0:
            return grid[0][0]
        best = float("inf")
        if r > 0:
            best = min(best, recurse(r - 1, c))
        if c > 0:
            best = min(best, recurse(r, c - 1))
        return grid[r][c] + best

    return recurse(rows - 1, cols - 1)


class TestMinPathSum:
    def test_a_classic_example(self):
        grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
        assert min_path_sum(grid) == 7

    def test_a_single_cell(self):
        assert min_path_sum([[5]]) == 5

    def test_a_single_row(self):
        assert min_path_sum([[1, 2, 3]]) == 6

    def test_a_single_column(self):
        assert min_path_sum([[1], [2], [3]]) == 6


class TestMinPathSumWithPath:
    def test_the_reconstructed_path_sums_to_the_reported_cost(self):
        grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
        cost, path = min_path_sum_with_path(grid)
        assert cost == 7
        assert sum(grid[r][c] for r, c in path) == cost

    def test_the_path_starts_and_ends_correctly_and_only_moves_right_or_down(self):
        grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
        _, path = min_path_sum_with_path(grid)
        assert path[0] == (0, 0)
        assert path[-1] == (2, 2)
        for (r1, c1), (r2, c2) in zip(path, path[1:]):
            assert (r2 == r1 + 1 and c2 == c1) or (r2 == r1 and c2 == c1 + 1)


class TestValidation:
    def test_an_empty_grid_is_rejected(self):
        with pytest.raises(GridError):
            min_path_sum([])

    def test_ragged_rows_are_rejected(self):
        with pytest.raises(GridError):
            min_path_sum([[1, 2], [3]])


class TestRandomStressAgainstBruteForce:
    def test_many_random_grids_match_a_memoized_recursive_reference(self):
        """The core correctness property: the O(cols)-space
        row-sweep DP must find the same minimum path sum as an
        independent memoized recursive reference that explores
        both "from above" and "from the left" at every cell -
        confirming the space-optimized sweep loses no information
        needed for the final answer, across many random grid
        shapes and value ranges."""
        rng = random.Random(1)
        for _ in range(100):
            rows = rng.randint(1, 8)
            cols = rng.randint(1, 8)
            grid = [[rng.randint(0, 20) for _ in range(cols)] for _ in range(rows)]
            expected = _brute_force(grid)
            assert min_path_sum(grid) == expected
            cost, path = min_path_sum_with_path(grid)
            assert cost == expected
            assert sum(grid[r][c] for r, c in path) == cost

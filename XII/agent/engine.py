import itertools

import sympy as s

def simple_roots(rank):
    """Columns e_i-e_(i+1) in Euclidean R^(rank+1)."""
    if type(rank) is not int or rank < 1:
        raise ValueError('positive integer A-series rank required')
    return s.Matrix(rank + 1, rank, lambda i, j: int(i == j) - int(i == j + 1))

def positive_roots(rank):
    """Finite A_r, expressed in the simple root basis."""
    simple_roots(rank)
    return tuple((tuple((int(i <= k < j) for k in range(rank))) for (i, j) in itertools.combinations(range(rank + 1), 2)))

def root_periods(tensions):
    """Signed pairings with A_r positive roots; input is not a state count."""
    rank = len(tensions)
    x = s.Matrix(tensions)
    return {root: (s.Matrix(root).T * x)[0] for root in positive_roots(rank)}

calculate = root_periods

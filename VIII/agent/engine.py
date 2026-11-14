from itertools import permutations, product

import sympy as s

def four_form(n, planes):
    """Return F_abcd for a sum of oriented four-planes (one-based labels)."""
    tensor = s.MutableDenseNDimArray.zeros(n, n, n, n)
    for (plane, coefficient) in planes:
        if len(plane) != 4 or len(set(plane)) != 4 or any((not 1 <= i <= n for i in plane)):
            raise ValueError('invalid oriented four-plane')
        for perm in permutations(range(4)):
            inversions = sum((perm[i] > perm[j] for i in range(4) for j in range(i + 1, 4)))
            indices = tuple((plane[i] - 1 for i in perm))
            tensor[indices] += (-1) ** inversions * coefficient
    return tensor

calculate = four_form

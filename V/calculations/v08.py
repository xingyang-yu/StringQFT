"""Finite GV arithmetic, conditional on the sourced protected free energy.

No state existence, integrality theorem, or all-genus assertion is computed here.
Indices: rows g=0..G, columns d=1..D. Coupling lambda = scale*u.
"""
from fractions import Fraction as Q
from functools import lru_cache
import json
import sympy as s


def _integer(x, low, high):
    if isinstance(x, bool) or not isinstance(x, int) or not low <= x <= high:
        raise ValueError('bounded integer required')
    return x


def _scale(value):
    value = Q(value)
    if value <= 0:
        raise ValueError('positive formal coupling scale required')
    return value


@lru_cache(None)
def kernel(h, g):
    """Coefficient of x^(2g-2) in (2 sin(x/2))^(2h-2)."""
    _integer(h, 0, 5)
    _integer(g, 0, 5)
    if h > g:
        return Q(0)
    x = s.Symbol('x')
    c = s.series((2*s.sin(x/2))**(2*h-2), x, 0, 2*g+1).removeO().expand().coeff(x, 2*g-2)
    return Q(int(s.numer(c)), int(s.denom(c)))


def forward(invariants, degree=4, genus=3, scale=Q(1)):
    """All D*(G+1) connected coefficients; unspecified primitives are zero.

    Invariant keys are (positive degree, nonnegative genus label), not covers.
    This one-ray truncation assumes a free primitive ray; no torsion inference.
    """
    _integer(degree, 1, 6)
    _integer(genus, 0, 5)
    scale = _scale(scale)
    for (b, h), value in invariants.items():
        _integer(b, 1, degree)
        _integer(h, 0, genus)
        Q(value)
    out = [[Q(0) for _ in range(degree)] for _ in range(genus+1)]
    for (b, h), value in invariants.items():
        for k in range(1, degree//b+1):
            for g in range(h, genus+1):
                out[g][k*b-1] += Q(value)*kernel(h, g)*Q(k)**(2*g-3)*scale**(2*g-2)
    return out


def inverse(coefficients, scale=Q(1)):
    """Triangular recovery of rational candidates; integrality is not assumed."""
    if not coefficients or not coefficients[0]:
        raise ValueError('nonempty rectangular table required')
    genus, degree = len(coefficients)-1, len(coefficients[0])
    _integer(genus, 0, 5)
    _integer(degree, 1, 6)
    if any(len(row) != degree for row in coefficients):
        raise ValueError('rectangular table required')
    scale = _scale(scale)
    n = {}
    for d in range(1, degree+1):
        for g in range(genus+1):
            residual = Q(coefficients[g][d-1])/scale**(2*g-2)
            for k in range(2, d+1):
                if d % k == 0:
                    residual -= sum(n.get((d//k, h), Q(0))*kernel(h,g)*Q(k)**(2*g-3) for h in range(g+1))
            residual -= sum(n[(d,h)]*kernel(h,g) for h in range(g))
            n[(d,g)] = residual  # diagonal kernel(g,g) = 1
    return n


def spin_character(multiplets):
    """Reduced multiplets (2jL,2jR,multiplicity), universal short factor removed.

    Return every Laurent coefficient of the signed trace, reduced ordinary
    dimension, and coefficients of z^h where z=2-y-y^-1.
    """
    y, z = s.symbols('y z')
    trace = s.Integer(0)
    dimension = 0
    max_l = 0
    for l, r, count in multiplets:
        _integer(l, 0, 6)
        _integer(r, 0, 6)
        _integer(count, 0, 1000)
        max_l = max(max_l, l)
        trace += count*(-1)**(l+r)*(r+1)*sum(y**m for m in range(-l,l+1,2))
        dimension += count*(l+1)*(r+1)
    trace = s.expand(trace)
    remainder, nh = trace, [0]*(max_l+1)
    for h in range(max_l, -1, -1):
        nh[h] = int(s.expand(remainder).coeff(y,h))*(-1)**h
        remainder = s.expand(remainder-nh[h]*(2-y-1/y)**h)
    if remainder != 0:
        raise ArithmeticError('not a symmetric integral spin character')
    return {'laurent': {m: int(trace.coeff(y,m)) for m in range(-max_l,max_l+1)},
            'n': nh, 'reduced_dimension': dimension}

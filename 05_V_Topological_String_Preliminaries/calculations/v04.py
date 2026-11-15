"""Exact formal-series calculations for the mirror-quintic worked example.

These are algebraic consequences of the period and Yukawa premises recorded in
sources.json. They do not establish the mirror theorem or enumerativity.
"""
from __future__ import annotations

from functools import lru_cache
from math import factorial

import sympy as S

z, q = S.symbols("z q")


def truncate(expr, var, degree):
    return S.series(expr, var, 0, degree + 1).removeO().expand()


@lru_cache(None)
def periods(degree=4):
    """Holomorphic period f0 and regular logarithmic part g through z^degree."""
    f0 = S.Integer(1)
    g = S.Integer(0)
    for n in range(1, degree + 1):
        a = S.Integer(factorial(5 * n)) / factorial(n) ** 5
        f0 += a * z**n
        g += 5 * a * (S.harmonic(5 * n) - S.harmonic(n)) * z**n
    return f0, S.expand(g)


def mirror_map(degree=4):
    f0, g = periods(degree)
    return truncate(z * S.exp(truncate(g / f0, z, degree - 1)), z, degree)


def inverse_mirror_map(degree=4):
    Q = mirror_map(degree)
    Z = q
    for _ in range(degree):
        Z = truncate(Z - (Q.subs(z, Z) - q) / S.diff(Q, z).subs(z, Z), q, degree)
    return Z


def flat_yukawa(degree=3):
    """Normalized Y_u=kappa_ttt^(w²=1), with u=2*pi*i*t=log(q).

    In the same fixed gauge, the tensor's u-component is (2*pi*i)^-3 Y_u.
    """
    Q = mirror_map(degree + 1)
    f0, _ = periods(degree)
    C_z = 5 / (1 - 3125 * z) / f0**2
    C_z *= (Q / (z * S.diff(Q, z))) ** 3
    return truncate(truncate(C_z, z, degree).subs(z, inverse_mirror_map(degree)), q, degree)


def primitive_from_yukawa(coupling, degree=3):
    """Invert a_m=sum_{d|m} n_d d^3 at positive degree."""
    n = {}
    for m in range(1, degree + 1):
        am = S.expand(coupling).coeff(q, m)
        n[m] = S.simplify((am - sum(n[d] * d**3 for d in n if m % d == 0)) / m**3)
    return n


def local_curve():
    """Hori--Vafa variables x=X3/X2, y=X4/X2, lambda=exp(t_HV)."""
    x, y, lam = S.symbols("x y lam", nonzero=True)
    return 1 + x + y + lam * x * y

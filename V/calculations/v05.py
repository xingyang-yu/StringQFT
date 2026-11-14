"""Finite IV.5 teaching calculations, conditional on supplied anomaly data.

These functions do not derive the BCOV worldsheet equation or a physical gap.
"""
from fractions import Fraction

import sympy as S

t, b, z = S.symbols("t b z")


def first_order_particular(a=Fraction(7, 3)):
    """Solve d_b F = a*t/(1-b)^2, with F(t,0)=2+3*t."""
    a = S.Rational(a.numerator, a.denominator)
    return a*t/(1-b) + 2 + (3-a)*t


def genus_one_particular(a=Fraction(5, 2)):
    """Solve d_t d_b F1 = a/(1-t-b)^2 with specified axis values."""
    a = S.Rational(a.numerator, a.denominator)
    return -a*S.log(1-t-b) + t**2 + 3*b


def recursion_source(g, cbar, d2_previous, first_derivatives):
    """Ordered g-split sum in the one-modulus BCOV source, with given covariant data.

    cbar is the full raised barred Yukawa coefficient. d2_previous and
    first_derivatives are supplied local covariant quantities, not inferred
    from arbitrary scalar functions by ordinary derivatives.
    """
    if g < 2 or set(first_derivatives) != set(range(1, g)):
        raise ValueError("all lower-genus first derivatives are required")
    nonseparating = S.Rational(cbar, 2)*S.Rational(d2_previous)
    separating = S.Rational(cbar, 2)*sum(
        S.Rational(first_derivatives[r])*S.Rational(first_derivatives[g-r])
        for r in range(1, g)
    )
    return nonseparating, separating, S.expand(nonseparating+separating)


def ambiguity(a0, a1, a2):
    """A fixed local meromorphic ansatz with s=1-z; not a global CY claim."""
    s = 1-z
    return S.Rational(a0)+S.Rational(a1)/s+S.Rational(a2)/s**2

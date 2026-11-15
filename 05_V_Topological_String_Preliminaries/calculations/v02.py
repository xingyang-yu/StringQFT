"""Small exact calculations for IV.2; no virtual-cycle theorem is proved here."""
from fractions import Fraction
from sympy import Matrix, Rational


def virtual_dimension(target_dimension, genus, markings, c1_beta):
    """Complex vdim from Riemann--Roch plus pointed-curve index."""
    if min(target_dimension, genus, markings) < 0:
        raise ValueError("negative dimension, genus, or marking count")
    return (target_dimension - 3) * (1 - genus) + c1_beta + markings


def projective_c1_pairing(projective_dimension, degree):
    if projective_dimension < 1 or degree < 0:
        raise ValueError("invalid projective target or effective degree")
    return (projective_dimension + 1) * degree


def cp1_map_deformations(degree):
    """h0,h1 of f*TCP1 = O(2d) for a degree-d smooth sphere map."""
    if degree < 0:
        raise ValueError("effective degree required")
    return (2 * degree + 1, 0)


def cp1_primary_degree_match(degree, point_insertions, identity_insertions=0):
    """Necessary complex-degree match, not a nonvanishing theorem."""
    n = point_insertions + identity_insertions
    return point_insertions == virtual_dimension(1, 0, n, 2 * degree)


def quantum_cp1_product(x, y, q):
    """(a+bH)*(c+dH) in Q[H,q]/(H^2-q), exact coefficients."""
    a, b = map(Fraction, x)
    c, d = map(Fraction, y)
    q = Fraction(q)
    return (a*c + b*d*q, a*d + b*c)


def local_rigid_p1_coefficient(primitive_counts, degree):
    """Genus-zero multicover arithmetic assuming rigid (-1,-1) curves."""
    if degree < 1:
        raise ValueError("positive degree required")
    return sum(Fraction(primitive_counts.get(r, 0), (degree // r)**3)
               for r in range(1, degree + 1) if degree % r == 0)


def mobius_map_for_triples(domain, target):
    """Solve three projective incidence constraints over Q; None means infinity."""
    if len(domain) != 3 or len(target) != 3 or len(set(domain)) != 3 or len(set(target)) != 3:
        raise ValueError("three distinct ordered points required on each side")
    def homogeneous(point):
        return (Rational(point), 1) if point is not None else (1, 0)
    rows = []
    for x, y in zip(domain, target):
        X, Z = homogeneous(x)
        Y, W = homogeneous(y)
        rows.append([W*X, W*Z, -Y*X, -Y*Z])
    constraints = Matrix(rows)
    null = constraints.nullspace()
    if constraints.rank() != 3 or len(null) != 1:
        raise ValueError("incidence constraints do not determine a unique projective matrix")
    a, b, c, d = null[0]
    if a*d-b*c == 0:
        raise ValueError("degenerate map")
    return (a, b, c, d), constraints.rank()

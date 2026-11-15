"""Bounded IV.1 calculations. Examples do not prove a global twist theorem."""
from fractions import Fraction
from sympy import Matrix, symbols

# Hori et al., Mirror Symmetry, printed p.402 / physical PDF p.422.
# m is twice Euclidean spin.
SUPERCHARGES = {
    "Q_minus": (1, -1, 1),
    "Qbar_plus": (-1, 1, 1),
    "Qbar_minus": (1, 1, -1),
    "Q_plus": (-1, -1, -1),
}


def twisted_spins(charges=SUPERCHARGES):
    """Return untwisted, A, B spins from each (m,qV,qA) triple."""
    return {name: tuple(Fraction(x, 2) for x in (m, m + qv, m + qa))
            for name, (m, qv, qa) in charges.items()}


def finite_complex(a=2, b=3):
    """C0=(u,v), C1=(x,y,z), C2=(w); columns are basis images."""
    d0 = Matrix([[a, 0], [b, 0], [0, 0]])
    d1 = Matrix([[b, -a, 0]])
    return d0, d1


def cohomology_dimensions(a=2, b=3):
    d0, d1 = finite_complex(a, b)
    if d1 * d0 != Matrix.zeros(1, 2):
        raise ValueError("non-nilpotent differential")
    return (2-d0.rank(), 3-d0.rank()-d1.rank(), 1-d1.rank())


def axial_anomaly(charge_rows):
    """U(1)^k charge sums controlling the sourced axial theta shift."""
    if not charge_rows or len(set(map(len, charge_rows))) != 1:
        raise ValueError("nonempty rectangular charge matrix required")
    return tuple(sum(row[j] for row in charge_rows) for j in range(len(charge_rows[0])))


def classical_cp1_product(left, right):
    """Cup product in basis (1,H) of ordinary H*(CP1), with deg H=2."""
    a, b = left
    c, d = right
    return (a*c, a*d+b*c)  # H^2=0: target real dimension is two.


def affine_flat_map(a, b):
    """phi=a*z+b*zbar+c, with complex a,b; local flat target."""
    return {"d_z": a, "d_zbar": b, "A_locus": b == 0,
            "B_locus": a == 0 and b == 0,
            "A_residual_sq": abs(b)**2, "B_residual_sq": abs(a)**2+abs(b)**2}

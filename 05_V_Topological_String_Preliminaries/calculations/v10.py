"""Conditional IV.10 algebra. Physical premises are in science_spine.md."""
from fractions import Fraction as Q
from math import factorial


def insertions(g):
    if isinstance(g, bool) or not isinstance(g, int) or not 1 <= g <= 12:
        raise ValueError('genus must be an integer from 1 to 12')
    return {'gravitons': 2, 'graviphotons': 2*g-2,
            'component_each': g-1, 'residual_psi_each': g-1}


def contractions(g, f):
    if not 2 <= g <= 12:
        raise ValueError('this two-contraction calculation requires g >= 2')
    f = Q(f)
    return {'invariant_coefficients': [g*f, 2*g*(g-1)*f, Q(0)],
            'helicity_amplitudes': [factorial(g)**2*f, -factorial(g)**2*f]}


def units(g, rho):
    if not 1 <= g <= 12 or Q(rho) <= 0:
        raise ValueError('positive field rescaling and genus >= 1 required')
    n = 2*g-2
    return {'operator_dimension': 4+2*n, 'coefficient_dimension': -2*n,
            'weyl_coefficient_weight': -n, 'coefficient_rescale': Q(rho)**(-n)}


def local_limit(g, f_exponent=0, field_exponent=0):
    """M=3 mu/epsilon; Fcan=5 mu^2 epsilon^b; f=f0 epsilon^a.

    Density refers to a fixed geometric curvature. Canonical two-graviton
    amplitude supplies another M^-2, with momentum and eta fixed.
    """
    n = 2*g-2
    density = Q(f_exponent) + 2*n + n*Q(field_exponent)
    return {'density_exponent': density, 'two_graviton_exponent': density+2}


def engineering_ratio(epsilon, lam, a, cb=Q(7, 3), cf=Q(5, 2)):
    if epsilon <= 0 or a == 0 or lam <= 0 or cb <= 0 or cf <= 0:
        raise ValueError('regular positive scaling patch and nonzero a required')
    qb = cb*(epsilon*lam)**4
    tf = cf*epsilon*a
    return qb/tf**4




def metric_model(c, m):
    """Supplied positive quadratic Kahler metric and real nonnegative mass."""
    c, m = Q(c), Q(m)
    if c <= 0 or m < 0:
        raise ValueError('positive kinetic metric and nonnegative real m required')
    return {'kinetic': c, 'potential_coefficient': m*m/c, 'canonical_mass_squared': m*m/(c*c)}

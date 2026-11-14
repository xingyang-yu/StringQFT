"""Bounded, convention-specific IV.3 calculations; not a theorem prover."""
from fractions import Fraction
from math import factorial


def quintic_coefficients(order, c0=1):
    """L=theta^4-5z(5theta+1)...(5theta+4), c_0 supplied."""
    if order < 0 or order > 12:
        raise ValueError("order must be 0..12")
    c = [Fraction(c0)]
    for n in range(1, order + 1):
        c.append(c[-1] * Fraction(5 * (5*n-4)*(5*n-3)*(5*n-2)*(5*n-1), n**4))
    return c


def operator_residual(c):
    """Coefficients of L sum c_n z^n, through the available order."""
    out = [Fraction(0)]
    for n in range(1, len(c)):
        out.append(n**4*c[n] - 5*(5*n-4)*(5*n-3)*(5*n-2)*(5*n-1)*c[n-1])
    return out


def log_analytic_coefficients(order):
    """f_log=f0 log(z)+g, normalized g(0)=0, via Frobenius rho derivative."""
    c = quintic_coefficients(order)
    def H(m): return sum((Fraction(1,k) for k in range(1,m+1)), Fraction(0))
    return [c[n]*5*(H(5*n)-H(n)) for n in range(order+1)]


def elliptic_periods(scale, tau):
    """E_tau=C/(Z+tau Z), A:0->1, B:0->tau, Omega=scale*du."""
    return scale, scale*tau


def symplectic_two_by_two(M):
    if len(M)!=2 or any(len(row)!=2 for row in M):
        return False
    a,b=M[0]; c,d=M[1]
    return all(type(x) is int for row in M for x in row) and a*d-b*c==1

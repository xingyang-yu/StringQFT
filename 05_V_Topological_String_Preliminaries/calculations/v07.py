"""Finite unrefined-vertex calculations; source frame: IKP v2 (7),(9),(10).

q_v=r**2, x_i=r**(1-2*i), u=q_v**-1; formal Q=q_C.
The conifold routine returns EVERY coefficient Q**0,...,Q**order.
No finite calculation establishes the physical vertex prescription.
"""
import json
import sympy as s


def partitions(n, largest=None):
    if n == 0:
        yield ()
        return
    for first in range(min(n, n if largest is None else largest), 0, -1):
        for rest in partitions(n-first, first):
            yield (first,) + rest


def transpose(lam):
    return tuple(sum(a >= j for a in lam) for j in range(1, max(lam, default=0)+1))


def kappa(lam):
    return sum(a*(a-2*i+1) for i, a in enumerate(lam, 1))


def schur_hook(lam, r):
    """Principal specialization in the q_v=r^2 frame, as a rational function."""
    r = s.sympify(r)
    lt = transpose(lam)
    nlam = sum(i*a for i, a in enumerate(lam))
    denominator = s.prod(1-r**(-2*(a-j+lt[j-1]-i+1))
                         for i, a in enumerate(lam, 1) for j in range(1, a+1))
    return s.cancel(r**(-sum(lam)-2*nlam)/denominator)


def complete_specializations(order, r, nu=()):
    """h_0,...,h_order at x_i=r^(2nu_i-2i+1), via power sums."""
    r = s.sympify(r)
    h = [s.Integer(1)]
    power = [s.Integer(0)]
    for k in range(1, order+1):
        pk = r**k/(r**(2*k)-1)
        pk += sum(r**(k*(2*a-2*i+1))-r**(k*(-2*i+1))
                  for i, a in enumerate(nu, 1))
        power.append(s.cancel(pk))
        h.append(s.cancel(sum(power[j]*h[k-j] for j in range(1,k+1))/k))
    return h


def skew_schur(lam, eta, r, nu=()):
    if len(eta)>len(lam) or any(b>a for a,b in zip(lam,eta)):
        return s.Integer(0)
    if not lam:
        return s.Integer(1)
    ell=len(lam)
    padded=eta+(0,)*(ell-len(eta))
    order=max(lam[i]-padded[j]-i+j for i in range(ell) for j in range(ell))
    h=complete_specializations(max(order,0),r,nu)
    return s.cancel(s.det(s.Matrix(ell,ell,lambda i,j:
        h[lam[i]-padded[j]-i+j] if lam[i]-padded[j]-i+j>=0 else 0)))


def vertex(lam, mu, nu, r):
    """IKP (7); bounded examples in checks have total external size <=3."""
    r=s.sympify(r)
    lt=transpose(lam)
    summands=[]
    for n in range(min(sum(lam),sum(mu))+1):
        for eta in partitions(n):
            summands.append(skew_schur(lt,eta,r,nu)*
                            skew_schur(mu,eta,r,transpose(nu)))
    return s.cancel(r**kappa(lam)*schur_hook(nu,r)*sum(summands))


def framing_factor(lam, framing, r):
    """Change the frame on the slot carrying lam: (-1)^(f|lam|)q_v^(f kappa/2)."""
    return s.Integer(-1)**(framing*sum(lam))*s.sympify(r)**(framing*kappa(lam))


def conifold_coefficients(order, r, framing=0):
    """Extra LEFT-slot framing only; nonzero framing is a changed test amplitude.

    It is not an alternative evaluation of the unchanged closed geometry.
    The matched resolved-conifold frame uses framing=0.
    """
    return [s.cancel(sum(s.Integer(-1)**d*schur_hook(lam,r)*
               schur_hook(transpose(lam),r)*framing_factor(lam,framing,r)
               for lam in partitions(d))) for d in range(order+1)]


def connected_coefficients(z):
    """Q-adic log after exact division by nonzero z[0]; output f[0]=0."""
    if not z or z[0]==0:
        raise ValueError('degree-zero factor must be invertible')
    c=[s.cancel(s.sympify(a)/s.sympify(z[0])) for a in z]
    f=[s.Integer(0)]
    for n in range(1,len(c)):
        f.append(s.cancel(c[n]-sum((k*f[k]*c[n-k] for k in range(1,n)),s.Integer(0))/n))
    return f


def exponential_coefficients(f):
    if not f or f[0]!=0:
        raise ValueError('reduced free energy must have zero constant term')
    z=[s.Integer(1)]
    for n in range(1,len(f)):
        z.append(s.cancel(sum(k*f[k]*z[n-k] for k in range(1,n+1))/n))
    return z

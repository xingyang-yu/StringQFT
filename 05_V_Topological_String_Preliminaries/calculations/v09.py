"""Candidate IV.9 calculations. Mathematical consequences of stated ensemble premises.

All returned differentials are coefficients in the displayed z coordinates.
No routine identifies the matrix coupling with the physical string coupling.
"""
import sympy as S
from functools import lru_cache


def gaussian(m, t, order=10):
    """R_0 = hbar_m <Tr (x-M)^-1>_planar; moments of rho have mass one."""
    m, t = map(S.sympify, (m, t))
    if m.is_positive is not True or t.is_positive is not True:
        raise ValueError('real Gaussian control requires m,t > 0')
    x, u = S.symbols('x u')
    c = t/m
    # sqrt = x sqrt(1-4c/x^2) near physical infinity, not principal sqrt(x^2).
    w_u = (1-S.sqrt(1-4*c*u**2))/(2*c*u)
    ser = S.series(w_u, u, 0, order+2).removeO().expand()
    return dict(c=c, radius_squared=4*c,
                R0=(m*x-m*S.sqrt(x*x-4*c))/2,
                moments=[ser.coeff(u, k+1) for k in range(order+1)])


def quartic(m, g, t, order=8):
    """Symmetric regular real one-cut saddle, m,t>0 and g>=0."""
    m,g,t = map(S.sympify, (m,g,t))
    if m.is_positive is not True or t.is_positive is not True or g.is_nonnegative is not True:
        raise ValueError('requires m,t>0,g>=0')
    x,u=S.symbols('x u')
    s=8*t/(m+S.sqrt(m*m+12*g*t))
    b=m+g*s/2
    Ru=(m/u+g/u**3-(g/u**2+b)*S.sqrt(1-s*u*u)/u)/2
    rr=S.series(Ru,u,0,order+2).removeO().expand()
    moments=[S.simplify(rr.coeff(u,k+1)) for k in range(order+1)]
    return dict(A2=s,b=b,P=[m*t+g*moments[2],0,g*t],moments=moments)


@lru_cache(None)
def gaussian_recursion():
    """EO v4 (4-3),(4-9), with integral q -> 1/q and y=V'/2-R0.

    x=a(z+1/z), y=ma/2(z-1/z), ma^2=t. Both branches are retained.
    Production route: rational residues. Checks use Ward identities and Wick graphs.
    """
    q,p,r,s,t=S.symbols('q p r s t', nonzero=True)
    bar=1/q
    K=(1/(p-bar)-1/(p-q))/(2*t*(q-bar)*(1-1/q**2))
    Bqbar=-1/q**2/(q-bar)**2
    f11=K*Bqbar
    pieces11=[S.factor(S.residue(f11,q,e)) for e in (-1,1)]
    f03=K*((1/(q-r)**2)*(-1/q**2/(bar-s)**2)
           +(1/(q-s)**2)*(-1/q**2/(bar-r)**2))
    pieces03=[S.factor(S.residue(f03,q,e)) for e in (-1,1)]
    return dict(symbols=(p,r,s,t),kernel=K,
                branch11=pieces11,W11=S.factor(sum(pieces11)),
                branch03=pieces03,W03=S.factor(sum(pieces03)))


def genus1_moments(m,t,order=10):
    """Extract all coefficients through order from the *returned* W11, not a fixture."""
    m,t=map(S.sympify,(m,t))
    data=gaussian_recursion();p,_,_,T=data['symbols']
    u=S.symbols('u');a=S.sqrt(t/m)
    # w=1/z; x=a(w+1/w). Transform W11 as a one-form.
    w=(1-S.sqrt(1-4*a*a*u*u))/(2*a*u)
    wshort=S.series(w,u,0,order+4).removeO()
    z=1/wshort
    # dx/du=-u^-2, so R1=-u^2 W11(z) dz/du.
    expr=-u*u*data['W11'].subs({p:z,T:t})*S.diff(z,u)
    ser=S.series(expr,u,0,order+2).removeO().expand()
    return [S.simplify(ser.coeff(u,k+1)) for k in range(order+1)]


def three_trace_coefficient(lengths,m,t):
    """Extract Gaussian W03 moment for positive trace lengths, including every leg."""
    data=gaussian_recursion();p,r,s,T=data['symbols']
    # W03 is a sum of two separable branch contributions. Extract each full leg.
    a=S.sqrt(S.sympify(t)/m);u=S.symbols('u')
    zinv=(1-S.sqrt(1-4*a*a*u*u))/(2*a*u)
    out=0
    for e,piece in zip((-1,1),data['branch03']):
        weight=S.cancel(piece*(p-e)**2*(r-e)**2*(s-e)**2).subs(T,t)
        term=weight
        for k in lengths:
            # W03 / (dx1 dx2 dx3) leg: z'(x)/(z-e)^2.
            leg=u*u*S.diff(zinv,u)/(1-e*zinv)**2
            term*=S.series(leg,u,0,k+2).removeO().expand().coeff(u,k+1)
        out+=term
    return S.simplify(out)

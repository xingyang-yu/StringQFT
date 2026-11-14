"""IV.6 finite mathematical examples, conditional on the chapter's stated dictionaries.

Run with /usr/bin/python3 -B. SymPy 1.14; does not validate a physical spectrum.
"""
from itertools import combinations, product
import sympy as sp


def boundary_geometry(g=sp.Rational(3, 2)):
    if g <= 0:
        raise ValueError('positive metric required')
    # Real coordinate order x1,y1,x2,y2,x3,y3.
    j = sp.diag(*[sp.Matrix([[0, 2*g], [-2*g, 0]]) for _ in range(3)])
    lagrangian = sp.zeros(6, 3)
    for a in range(3):
        lagrangian[2*a, a] = 1
    complex_line = sp.eye(6)[:, :2]
    return {'kahler_matrix': j, 'real_metric': 2*g*sp.eye(6),
            'lagrangian_frame': lagrangian, 'complex_line_frame': complex_line,
            'lagrangian_pullback': lagrangian.T*j*lagrangian,
            'complex_line_pullback': complex_line.T*j*complex_line}


def wedge_basis(left, right):
    if set(left) & set(right):
        return 0, ()
    inversions = sum(a > b for a in left for b in right)
    return (-1)**inversions, tuple(sorted(left + right))


def torus_complex(holonomies=(sp.diag(1, -1), sp.eye(2), sp.eye(2)), scale=sp.Rational(5, 3)):
    """Cellular local-system model of End(E) on T^3, not a mode cutoff."""
    if len(holonomies) != 3 or scale == 0:
        raise ValueError('three commuting invertible holonomies and nonzero scale required')
    if any(h.det() == 0 for h in holonomies):
        raise ValueError('invertible holonomies required')
    if any(a*b != b*a for a, b in combinations(holonomies, 2)):
        raise ValueError('commuting holonomies required')
    basis = []
    for i, j in product(range(2), repeat=2):
        e = sp.zeros(2); e[i, j] = 1; basis.append(e)
    actions = []
    for h in holonomies:
        actions.append(sp.Matrix.hstack(*[sp.Matrix(list(h*e*h.inv()-e)) for e in basis]))
    degrees = [list(combinations(range(3), p)) for p in range(4)]
    differentials = []
    for p in range(3):
        matrix = sp.zeros(4*len(degrees[p+1]), 4*len(degrees[p]))
        for col, subset in enumerate(degrees[p]):
            for a in range(3):
                sign, target = wedge_basis((a,), subset)
                if sign:
                    row = degrees[p+1].index(target)
                    matrix[4*row:4*row+4, 4*col:4*col+4] += scale*sign*actions[a]
        differentials.append(matrix)
    ranks = [d.rank() for d in differentials]
    dims = [4*len(s) for s in degrees]
    padded = [0]+ranks+[0]
    return {'differentials': differentials, 'chain_dimensions': dims, 'ranks': ranks,
            'betti': [dims[p]-padded[p]-padded[p+1] for p in range(4)]}


def koszul_point(a, b, sx=sp.Integer(2), sy=sp.Integer(3)):
    """Hom of the scaled resolution of O_0 into O_(a,b) on affine C^2."""
    if sx == 0 or sy == 0:
        raise ValueError('resolution requires nonzero generator rescalings')
    x, y = sp.symbols('x y')
    d1 = sp.Matrix([[sx*x, sy*y]])
    d2 = sp.Matrix([-sy*y, sx*x])
    c0 = d1.subs({x: a, y: b}).T
    c1 = d2.subs({x: a, y: b}).T
    r0, r1 = c0.rank(), c1.rank()
    return {'resolution_d1': d1, 'resolution_d2': d2,
            'delta0': c0, 'delta1': c1, 'ranks': [r0, r1],
            'betti': [1-r0, 2-r0-r1, 1-r1]}


def cyclic_ext(order, tangent_weights):
    """Entry (i,j) is Ext^p(S_j,S_i), in the stated arrow convention."""
    if order < 1 or not tangent_weights:
        raise ValueError('positive order and nonempty tangent representation required')
    n = len(tangent_weights)
    tables = []
    for p in range(n+1):
        t = sp.zeros(order)
        for subset in combinations(range(n), p):
            weight = sum(tangent_weights[a] for a in subset)
            for i in range(order):
                t[i, (i+weight) % order] += 1
        tables.append(t)
    euler = sp.zeros(order)
    for p, t in enumerate(tables):
        euler += (-1)**p*t
    return {'ext': tables, 'euler': euler,
            'matter_grades': list(range(n-1)),
            'determinant_weight': sum(tangent_weights) % order}


def exterior_products(scales=(sp.Integer(1), sp.Integer(2), sp.Integer(3), sp.Integer(5))):
    """Full Yoneda table for the point of C^2 in the basis 1,2e1,3e2,5e12."""
    scales = tuple(sp.sympify(s) for s in scales)
    if any(s == 0 for s in scales) or scales[0] != 1:
        raise ValueError('nonzero basis scales and fixed unit required')
    basis = [(), (0,), (1,), (0, 1)]
    table = sp.MutableDenseNDimArray.zeros(4, 4, 4)
    for i, left in enumerate(basis):
        for j, right in enumerate(basis):
            sign, target = wedge_basis(left, right)
            if sign:
                k = basis.index(target)
                table[i, j, k] = sign*scales[i]*scales[j]/scales[k]
    return {'degrees': [0, 1, 1, 2], 'table': table}


def higher_product(coefficient=sp.Rational(7, 3)):
    """Reduced minimal A-infinity toy: m2=0, m3(u,u,u)=coefficient*v.

    Degrees u=1,v=2. No cyclic pairing, CY realization or amplitude asserted.
    All nested m3 terms vanish separately; all other operations are zero.
    """
    tensor = sp.MutableDenseNDimArray.zeros(2, 2, 2, 2)
    tensor[0, 0, 0, 1] = coefficient
    return {'degrees': [1, 2], 'm3': tensor, 'operation_degree': -1}

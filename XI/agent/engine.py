from sympy import Matrix, Rational, diff, diag, eye, integrate, oo, pi, simplify, symbols, zeros

def transition(u, v):
    return (u ** 2 * v, 1 / u)

def intersection(rank):
    """Self-degrees from normal gluing, incidence from pairs sharing a chart."""
    (u, v) = symbols('u v', nonzero=True)
    normal_factor = diff(transition(u, v)[0], v)
    degree = -normal_factor.as_powers_dict()[u]
    supports = [{i, i + 1} for i in range(rank)]
    return Matrix(rank, rank, lambda i, j: degree if i == j else len(supports[i] & supports[j]))

calculate = intersection

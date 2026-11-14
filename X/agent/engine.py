from sympy import Matrix, eye, symbols, simplify, Integer

S = Matrix([[0, -1], [1, 0]])

def K(z):
    """DHIK (7.40)/(7.43), acting on a string charge column across the stated cut."""
    return eye(2) + z * z.T * S

def ordered_total(charges):
    """Left-to-right seven-branes, downward cuts: DHIK (7.42)."""
    out = eye(2)
    for z in charges:
        out = K(z) * out
    return out

calculate = ordered_total

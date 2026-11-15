import sympy as s

def delta(f, g):
    return s.expand(4 * f ** 3 + 27 * g ** 2)

calculate = delta

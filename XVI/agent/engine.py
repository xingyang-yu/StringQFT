import sympy as s

def torus_gram(R6, R5, kappa):
    return s.Matrix([[R6 ** 2, R6 ** 2 * kappa], [R6 ** 2 * kappa, R5 ** 2 + R6 ** 2 * kappa ** 2]])

calculate = torus_gram

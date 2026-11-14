from fractions import Fraction

def intercept(dimension):
    if type(dimension) is not int or dimension < 3:
        raise ValueError('integer target dimension >=3 required')
    return Fraction(dimension - 2, 24)

calculate = intercept

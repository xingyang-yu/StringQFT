from fractions import Fraction

def gluing_coefficient(mode: int, neumann: bool) -> Fraction:
    """Spacelike positive-metric NN/DD scalar coefficient; time needs eta lowering."""
    if type(mode) is not int or mode < 1:
        raise ValueError('mode must be positive')
    return Fraction(-1 if neumann else 1, mode)

calculate = gluing_coefficient

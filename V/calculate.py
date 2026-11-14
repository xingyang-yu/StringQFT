"""Run one Volume V calculation on the inputs documented in the example list."""
import argparse
from fractions import Fraction
from importlib import import_module

EXAMPLES = {
    1: ("axial_anomaly", [[(2,), (-3,), (4,)]]),
    2: ("quantum_cp1_product", [(2, 3), (4, 1), Fraction(3, 7)]),
    3: ("quintic_coefficients", [3, Fraction(5, 2)]),
    4: ("primitive_from_yukawa", [None, 2]),
    5: ("recursion_source", [3, 4, 7, {1: 3, 2: 5}]),
    6: ("koszul_point", [3, 4, 5, 7]),
    7: ("conifold_coefficients", [2, 3]),
    8: ("forward", [{(1, 0): 1}, 4, 3, Fraction(2)]),
    9: ("quartic", [3, 2, 4, 6]),
    10: ("contractions", [4, Fraction(3, 11)]),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapter", type=int, choices=EXAMPLES)
    chapter = parser.parse_args().chapter
    module = import_module(f"calculations.v{chapter:02d}")
    name, arguments = EXAMPLES[chapter]
    if chapter == 4:
        # Use a formal coupling with synthetic positive-degree coefficients.
        arguments = [5 + 17 * module.q + 73 * module.q**2, 2]
    print(getattr(module, name)(*arguments))


if __name__ == "__main__":
    main()

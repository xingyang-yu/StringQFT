"""Run the selected volume calculation on bounded JSON inputs."""
import json
from pathlib import Path
import sys
from types import GeneratorType

import sympy as s

from engine import calculate


def normalize(value):
    if isinstance(value, s.MatrixBase):
        return normalize(value.tolist())
    if isinstance(value, s.NDimArray):
        return normalize(value.tolist())
    if isinstance(value, (list, tuple, GeneratorType)):
        return [normalize(x) for x in value]
    if isinstance(value, dict):
        return [[normalize(k), normalize(v)] for k, v in sorted(value.items())]
    if type(value) in (int, bool) or value is None:
        return value
    if getattr(value, 'is_Integer', False):
        return int(value)
    return str(value)


def bounded(value, depth=0):
    if depth > 8:
        return False
    if type(value) is int:
        return abs(value) <= 100
    if type(value) is bool:
        return True
    if isinstance(value, str):
        import re
        return re.fullmatch(r'-?[0-9]{1,8}(?:/[1-9][0-9]{0,7})?', value) is not None
    return isinstance(value, list) and len(value) <= 16 and all(bounded(x, depth+1) for x in value)


def run(args):
    spec = json.loads(Path(__file__).with_name('tool.json').read_text())
    if not isinstance(args, list) or len(args) != len(spec['parameters']) or not bounded(args):
        raise ValueError('expected a bounded argument list with the documented arity')
    for value, kind in zip(args, spec['parameters']):
        if kind == 'positive' and not (type(value) is int and 1 <= value <= 12):
            raise ValueError('expected an integer from 1 to 12')
        if kind == 'integer' and type(value) is not int:
            raise ValueError('expected an integer')
        if kind == 'flag' and type(value) is not bool:
            raise ValueError('expected a boolean')
        if kind == 'list' and not isinstance(value, list):
            raise ValueError('expected an array')
    volume = spec['volume']
    if volume == 'VIII':
        if args[0] > 6:
            raise ValueError('four-form dimension must be at most six')
        args[1] = [(plane, s.Rational(coefficient)) for plane, coefficient in args[1]]
    elif volume == 'X':
        args[0] = [s.Matrix(z) for z in args[0]]
    elif volume == 'XVI':
        args = list(map(s.Rational, args))
        if args[0] <= 0 or args[1] <= 0:
            raise ValueError('torus radii must be positive')
    elif volume == 'XVIII':
        args = [{tuple(key): s.Matrix(matrix) for key, matrix in form} for form in args]
    return normalize(calculate(*args))


if __name__ == '__main__':
    try:
        raw = sys.stdin.read(4097)
        if len(raw) > 4096:
            raise ValueError('input too large')
        result = run(json.loads(raw))
    except (ArithmeticError, ValueError, TypeError, IndexError, AttributeError) as error:
        print(json.dumps({'error': str(error)}))
        raise SystemExit(2)
    print(json.dumps({'result': result}))

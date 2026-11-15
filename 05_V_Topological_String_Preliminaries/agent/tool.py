"""JSON stdin/stdout tools for bounded exact GV arithmetic on one free ray."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
CALCULATION_ROOT = ROOT if (ROOT / 'calculations').is_dir() else ROOT / 'candidate'
sys.path.insert(0, str(CALCULATION_ROOT))
from calculations import v08


def rational(value):
    if type(value) is int and abs(value) < 10**24:
        return Fraction(value)
    if isinstance(value, str) and re.fullmatch(r'-?[0-9]{1,24}(/[1-9][0-9]{0,23})?', value):
        return Fraction(value)
    raise ValueError('expected an exact bounded integer or rational string')


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError('duplicate input field')
    return result


def as_strings(table):
    return [[str(value) for value in row] for row in table]


def execute(operation, data):
    if operation == 'forward':
        if not isinstance(data, dict) or set(data) != {'degree', 'genus', 'scale', 'primitives'}:
            raise ValueError('expected degree, genus, scale and primitives')
        inventory = {}
        if not isinstance(data['primitives'], list) or len(data['primitives']) > 36:
            raise ValueError('expected at most 36 primitive entries')
        for item in data['primitives']:
            if not isinstance(item, dict) or set(item) != {'degree', 'genus', 'value'}:
                raise ValueError('invalid primitive entry')
            key = item['degree'], item['genus']
            if any(type(v) is not int for v in key) or key in inventory:
                raise ValueError('primitive indices must be unique integer pairs')
            inventory[key] = rational(item['value'])
        scale = rational(data['scale'])
        return {'gw': as_strings(v08.forward(inventory, data['degree'], data['genus'], scale))}
    if operation != 'inverse' or not isinstance(data, dict) or set(data) != {'scale', 'gw'}:
        raise ValueError('inverse expects scale and gw')
    scale = rational(data['scale'])
    table = data['gw']
    if (not isinstance(table, list) or not 1 <= len(table) <= 6
            or any(not isinstance(row, list) or not 1 <= len(row) <= 6 for row in table)):
        raise ValueError('expected a 1–6 by 1–6 table')
    gw = [[rational(value) for value in row] for row in table]
    inventory = v08.inverse(gw, scale)
    if v08.forward(inventory, len(gw[0]), len(gw) - 1, scale) != gw:
        raise ArithmeticError('inverse failed exact forward replay')
    return {
        'primitives': [{'degree': d, 'genus': h, 'value': str(value)}
                       for (d, h), value in inventory.items()],
        'noninteger_positions': [{'degree': d, 'genus': h}
                                 for (d, h), value in inventory.items() if value.denominator != 1],
        'forward_roundtrip': True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=('forward', 'inverse'))
    args = parser.parse_args()
    try:
        data = sys.stdin.read(16385)
        if len(data) > 16384:
            raise ValueError('input exceeds 16384 characters')
        print(json.dumps(execute(args.operation, json.loads(data, object_pairs_hook=unique))))
    except (ValueError, TypeError, ZeroDivisionError) as error:
        print(json.dumps({'error': str(error)}))
        return 2
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

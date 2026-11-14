"""Retrieve the convention, call the tool and check a separate hand-derived case."""
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def call(script, args, data=None):
    return json.loads(subprocess.check_output(
        [sys.executable, '-B', str(script), *args], text=True,
        input=json.dumps(data) if data is not None else None,
    ))


if __name__ == '__main__':
    sections = call(HERE.parent / 'rag/retrieve.py', ['multicover winding sine pole'])
    assert sections[0]['id'] == 'V.8.3'
    # n_1^0=5, n_2^0=-2, a=3. Leading coefficients are 5/9 and
    # (-2 + 5/8)/9 = -11/72, computed directly from the winding weight.
    gw = {'scale': '3', 'gw': [['5/9', '-11/72']]}
    inverse = call(HERE / 'tool.py', ['inverse'], gw)
    assert [entry['value'] for entry in inverse['primitives']] == ['5', '-2']
    assert inverse['noninteger_positions'] == []
    forward = call(HERE / 'tool.py', ['forward'], {
        'degree': 2, 'genus': 0, 'scale': '3', 'primitives': inverse['primitives'],
    })
    assert forward['gw'] == gw['gw'] and inverse['forward_roundtrip']
    print(json.dumps({'citation': sections[0]['pdf'], 'inverse': inverse, **forward}, indent=2))

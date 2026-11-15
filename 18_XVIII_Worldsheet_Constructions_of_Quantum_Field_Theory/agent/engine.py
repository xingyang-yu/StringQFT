import sympy as s

N = 2

def clean(a):
    return {k: v.applyfunc(s.expand) for (k, v) in a.items() if any((s.expand(t) != 0 for t in v))}

def product(a, b):
    out = {}
    for (i, u) in a.items():
        for (j, v) in b.items():
            if set(i) & set(j):
                continue
            parity = sum((x > y for x in i for y in j))
            sign = (-1) ** parity
            ij = tuple(sorted(i + j))
            value = u * v
            out[ij] = out.get(ij, s.zeros(N)) + sign * value
    return clean(out)

calculate = product

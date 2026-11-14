def aij_modcount(n, weights):
    """a_{ij} = #{ w in Q : i + w == j (mod n) }  (orthogonality collapse)."""
    return [[sum((1 for w in weights if (i + w) % n == j)) for j in range(n)] for i in range(n)]

calculate = aij_modcount

import sympy as s

def cartan_from_embedding(rank):
    """Columns are consecutive differences in an orthonormal ambient basis."""
    base = s.eye(rank + 1)
    B = s.Matrix.hstack(*(base[:, j] - base[:, j + 1] for j in range(rank)))
    return (B.T * B, B)

calculate = cartan_from_embedding

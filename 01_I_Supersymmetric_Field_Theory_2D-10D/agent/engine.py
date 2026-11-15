import numpy as np

from functools import lru_cache

I2 = np.eye(2, dtype=complex)

SX = np.array([[0, 1], [1, 0]], dtype=complex)

SY = np.array([[0, -1j], [1j, 0]], dtype=complex)

SZ = np.array([[1, 0], [0, -1]], dtype=complex)

def _kron(mats):
    out = np.array([[1]], dtype=complex)
    for m in mats:
        out = np.kron(out, m)
    return out

def euclidean_gammas(n):
    """n hermitian Euclidean gamma matrices g_a with {g_a, g_b} = 2 delta_ab,
    of size 2^{floor(n/2)}, by the standard sigma_x/sigma_y/sigma_z recursion."""
    if n == 0:
        return []
    if n == 1:
        return [np.array([[1]], dtype=complex)]
    if n == 2:
        return [SX, SY]
    m = n if n % 2 == 0 else n - 1
    k = m // 2
    gammas = []
    for j in range(k):
        left = [SZ] * j
        right = [I2] * (k - j - 1)
        gammas.append(_kron(left + [SX] + right))
        gammas.append(_kron(left + [SY] + right))
    if n % 2 == 1:
        chir = _kron([SZ] * k)
        gammas.append(chir)
    return gammas[:n]

def dirac_gammas(d):
    """d Lorentzian gammas (mostly plus): Gamma^0 = i * g_0 (so (Gamma^0)^2=-1),
    Gamma^i = g_i (spacelike, square +1). {Gamma^mu,Gamma^nu}=2 eta^{mu nu},
    eta=diag(-,+,...,+)."""
    g = euclidean_gammas(d)
    G = [1j * g[0]] + [g[i] for i in range(1, d)]
    return G

def chirality(d, G):
    """Gamma_* for even d with Gamma_*^2 = 1, anticommuting with every Gamma^mu."""
    if d % 2 != 0:
        return None
    prod = np.eye(G[0].shape[0], dtype=complex)
    for m in G:
        prod = prod @ m
    sq = prod @ prod
    scale = sq[0, 0]
    prod = prod / np.sqrt(scale)
    return prod

def _nullspace(M, tol=1e-08):
    """Right nullspace of M (columns), via SVD. full_matrices=False so the (huge)
    left singular block U is never materialized -- vh (n_col x n_col) is all we need."""
    (s, vh) = np.linalg.svd(M, full_matrices=False)[1:]
    rank = int(np.sum(s > tol * max(1.0, s[0])))
    return vh[rank:].conj().T

def _intertwiner(G, eta):
    """Solve for B (up to scale) with B Gamma_mu = eta Gamma_mu^* B for all mu.
    Vectorized: (Gamma_mu^T (x) I - eta I (x) Gamma_mu^*) vec(B) = 0.
    Returns a normalized B, or None if the solution space is empty."""
    n = G[0].shape[0]
    rows = [np.kron(m.T, np.eye(n)) - eta * np.kron(np.eye(n), m.conj()) for m in G]
    ns = _nullspace(np.vstack(rows))
    if ns.shape[1] == 0:
        return None
    B = ns[:, 0].reshape(n, n)
    nrm = np.sqrt(np.abs(np.trace(B.conj().T @ B)) / n)
    return B / nrm if nrm > 1e-12 else None

@lru_cache(maxsize=None)
def _reality_type(d):
    """The spinor reality TYPE in Lorentzian dimension d, computed from the gammas:
    build B with B Gamma = eta Gamma^* B, read the Majorana sign epsilon in
    B B^* = epsilon 1 (epsilon=+1 real/Majorana, -1 quaternionic/symplectic), and
    the Weyl compatibility B Gamma_* = + Gamma_* B.  Returns (label, detail).
    Called only at the eight mod-8 representatives d=2..9 (fast)."""
    G = dirac_gammas(d)
    n = G[0].shape[0]
    weyl = d % 2 == 0
    (eps, Bsel, etasel) = (None, None, None)
    for eta in (1, -1):
        B = _intertwiner(G, eta)
        if B is None:
            continue
        BBstar = B @ B.conj()
        c = BBstar[0, 0]
        if np.allclose(BBstar, c * np.eye(n), atol=1e-06) and abs(c) > 1e-09:
            e = np.sign(c.real) if abs(c.imag) < 1e-06 else None
            if e is not None and (eps is None or e == 1):
                (eps, Bsel, etasel) = (int(e), B, eta)
    if eps is None:
        return ('W' if weyl else 'C', {'epsilon': None, 'weyl': weyl, 'eta': None, 'intertwiner_res': None, 'weyl_res': None})
    n = G[0].shape[0]
    intertwiner_res = max((np.max(np.abs(Bsel @ m - etasel * m.conj() @ Bsel)) for m in G))
    bbstar_res = np.max(np.abs(Bsel @ Bsel.conj() - eps * np.eye(n)))
    weyl_res = None
    mw_compatible = False
    if weyl:
        Gs = chirality(d, G)
        weyl_res = float(np.max(np.abs(Bsel @ Gs.conj() - Gs @ Bsel)))
        mw_compatible = bool(weyl_res < 1e-06)
    if eps == 1 and weyl and mw_compatible:
        label = 'MW'
    elif eps == 1:
        label = 'M'
    elif eps == -1 and weyl and mw_compatible:
        label = 'SMW'
    else:
        label = 'SM'
    return (label, {'epsilon': eps, 'weyl': weyl, 'eta': etasel, 'mw_compatible': mw_compatible, 'intertwiner_res': float(intertwiner_res), 'bbstar_res': float(bbstar_res), 'weyl_res': weyl_res})

def _count(label, d):
    """Minimal real supercharge count from the reality type and the Dirac dimension
    2^{floor(d/2)} (real = 2 x that).  MW/SMW are per chirality."""
    dirac_real = 2 * 2 ** (d // 2)
    return {'M': dirac_real // 2, 'MW': dirac_real // 4, 'SM': dirac_real, 'SMW': dirac_real // 2, 'W': dirac_real // 2, 'C': dirac_real}[label]

def reality(d):
    """Return (type_label, min_real_count, detail).  The reality TYPE depends only
    on (d-2) mod 8 (Bott periodicity of the real Clifford algebra Cl(d-1,1)), so it
    is computed from the gammas at the mod-8 representative d_rep in 2..9 and the
    minimal real count from the type and the actual-d Dirac dimension.  This makes
    the high-d (10, 11, ...) values genuine consequences of the low-d computation +
    the periodicity theorem, not a lookup."""
    d_rep = (d - 2) % 8 + 2
    (label, detail) = _reality_type(d_rep)
    return (label, _count(label, d), dict(detail, d_rep=d_rep))

def minimal_supercharges(d):
    """The minimal real supercharge count in Lorentzian dimension d (the count of
    a single minimal spinor; for MW/SMW it is the count PER chirality)."""
    return reality(d)[1]

def ladder_count(d, N):
    """Total real supercharges = (minimal count in d) x N, where N counts copies
    (for (p,q) in even d, pass N = p + q)."""
    return minimal_supercharges(d) * N

calculate = ladder_count

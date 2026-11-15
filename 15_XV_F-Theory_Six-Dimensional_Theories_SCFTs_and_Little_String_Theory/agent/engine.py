def D_roots(n):
    roots = []
    for i in range(n):
        for j in range(i + 1, n):
            for u in (1, -1):
                for v in (1, -1):
                    wt = [0] * n
                    (wt[i], wt[j]) = (u, v)
                    roots.append(tuple(wt))
    return tuple((sum((sum(wt) == k for wt in roots)) for k in (0, 2, -2)))

calculate = D_roots

def _cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def convex_hull(points):
    """Andrew's monotone chain. Returns the hull vertices in CCW order (no repeat)."""
    pts = sorted(set(map(tuple, points)))
    if len(pts) <= 1:
        return pts
    lower = []
    for p in pts:
        while len(lower) >= 2 and _cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and _cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]

def twice_area(verts):
    """Twice the Euclidean area of the polygon (an exact non-negative integer for a
    lattice polygon). For a toric diagram this equals G, the number of gauge nodes."""
    v = convex_hull(verts)
    s = 0
    n = len(v)
    for i in range(n):
        (x1, y1) = v[i]
        (x2, y2) = v[(i + 1) % n]
        s += x1 * y2 - x2 * y1
    return abs(s)

calculate = twice_area

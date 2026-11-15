def partitions(n, top=None):
    if n == 0:
        yield ()
        return
    for j in range(min(n, top or n), 0, -1):
        for tail in partitions(n - j, j):
            yield ((j,) + tail)

calculate = partitions

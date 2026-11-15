from collections import Counter

def partition_centralizer_dimension(partition, traceless=False):
    return sum((m * m for m in Counter(partition).values())) - int(traceless)

calculate = partition_centralizer_dimension

import sys, numpy as np
# load(featfile) -> (names index, matrix), cached as .npy
def load(f):
    import os; c = f + ".npy"
    if not os.path.exists(c) or os.path.getmtime(c) < os.path.getmtime(f): np.save(c, np.loadtxt(f, skiprows=1, dtype=np.int32, delimiter="\t"))
    return {k: i for i, k in enumerate(open(f).readline().split())}, np.load(c)

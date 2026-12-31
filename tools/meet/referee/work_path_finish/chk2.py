import numpy as np, random

def mk(h):
    N=1000*h; H0=N//2
    good=lambda r:(r>=4*h)&(r%(4*h)<2*h)&(r<=H0)
    return N,H0,good

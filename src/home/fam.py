import sys
def P(k): return "("*k+")"*k
def sp(legs): return "("+"".join(P(l) for l in legs)+")"
k=sys.argv[1]
if k=="legs":
    for a in sys.argv[2:]: print(sp(map(int,a.split(","))))
if k=="K":   # K b g: v with b leaves and a child c; c carries b branches g
    g=sys.argv[2]
    for b in map(int,sys.argv[3:]): print("("+"()"*b+"("+g*b+"))")

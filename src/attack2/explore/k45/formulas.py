# formulas.py -- closed forms; each returns (centre, [(mid, hub, leaves)]) with labels 0..m.
def opening(K,M):
    m=K*(M+2)
    return m,(m-M,0,list(range(m-M+1,m+1)))
def k4_even(M):
    assert M%2==0 and M>=2
    m,s0=opening(4,M)
    A=(3*M+7,3,list(range(M+6,3*M+3,2))+[3*M+5])
    B=(3*M+6,5,[6]+list(range(M+7,3*M+4,2)))
    C=(3*M+4,4,[2]+list(range(7,M+6)))
    return 1,[s0,A,B,C]
def k4_mod3(M):
    # cleanest family found by families.py: the three late hubs share 6..3M+5 by residue mod 3
    m,s0=opening(4,M)
    A=(3*M+7,3,[8+3*i for i in range(M)])
    B=(3*M+6,5,[6+3*i for i in range(M)])
    C=(3*M+4,4,[2]+[7+3*i for i in range(M-1)])
    return 1,[s0,A,B,C]
def k4_odd_mod3(M):
    m,s0=opening(4,M)
    A=(3*M+7,3,[7+3*i for i in range(M-1)]+[3*M+3])
    B=(3*M+6,4,[2]+[9+3*i for i in range(M-2)]+[3*M+5])
    C=(3*M+4,5,[6]+[8+3*i for i in range(M-1)])
    return 1,[s0,A,B,C]
def k5_mod4(M):
    m,s0=opening(5,M)
    A=(4*M+9,8,[9+4*i for i in range(M)])
    B=(4*M+8,4,[6+4*i for i in range(M)])
    C=(4*M+7,5,[2]+[12+4*i for i in range(M-1)])
    D=(4*M+6,3,[7+4*i for i in range(M)])
    return 1,[s0,A,B,C,D]
def k5_mod4b(M):
    m,s0=opening(5,M)
    A=(4*M+9,8,[9+4*i for i in range(M)])
    B=(4*M+8,5,[2]+[12+4*i for i in range(M-1)])
    C=(4*M+7,3,[7+4*i for i in range(M)])
    D=(4*M+6,4,[6+4*i for i in range(M)])
    return 1,[s0,A,B,C,D]

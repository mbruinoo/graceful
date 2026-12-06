import sys, time
from model import solve, to_core
from check import hyp
def eJ(md, V, J):
    for v in V: md.Add(v["b4"] == v["b2"] + J)
    for a, b in zip(V, V[1:]): md.Add(a["b2"] < b["b2"])
if __name__ == "__main__":
    for J in range(int(sys.argv[1]), int(sys.argv[2])+1):
        t = time.time(); r = solve(J, eJ, secs=float(sys.argv[3]))
        print(J, r if isinstance(r, str) else hyp(J, to_core(J, r)["core"]), round(time.time()-t, 1), flush=True)
        if not isinstance(r, str) and len(sys.argv) > 4:
            for v in r: print('   u1=%(u1)2d b2=%(b2)2d u3=%(u3)2d b4=%(b4)2d bf=%(bf)2d d=%(d)2d' % v, ' L=', v['u1'], v['u1']+v['b2'], v['b2']+v['u3'], v['u3']+v['b4'], ' leaf', v['bf']-v['b4'])

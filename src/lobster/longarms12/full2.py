# section 4: page ten's two adversaries (independent families, equal lengths) with end stretches given [m, s-m].
import sys, time
sys.path.insert(0, '../longarms10')
import pos as P
old = P.pos
def fullpos(N, m, mu, memo, mirror):
    if N.h == 0: return [(m, N.size - m)]
    return old(N, m, mu, memo, mirror)
import indep
for name, f in (('two pieces', old), ('three pieces', fullpos)):
    P.pos = f; indep.pos = f
    for q in (1/3, 1/8):
        for r in (0.002, 0.1):
            out = []
            for H in range(1, 10):
                t = time.time(); out.append('%.3f' % indep.run(q, r, False, H, 4, 1))
                if time.time() - t > 40: break
            print('%s, q %.3f, w/end %g: worst share lost, heights 1..: %s' % (name, q, r, ' '.join(out)), flush=True)

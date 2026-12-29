# control.py: LONG_ARMS_7.md. Three things that must FAIL; exit status 1 if any of them succeeds.
import subprocess, sys, bottom
# 1. with a and b uncut and s lowest there is no rough labelling when a = b (the free end would sit on a rim)
found = any(bottom.solve(T, 0.3, 0.4) is not None for T in bottom.types((0, 0, 0)))
print('control 1 (uncut stretches at a = b):', 'FOUND, wrong' if found else 'none found, as it must be')
# 2. a certificate with two boundaries exchanged must not give a labelling
subprocess.run(['python3', 'make.py', '0.3', '0.4', '0.5', 'cert.tmp'], check=True, capture_output=True)
L = open('cert.tmp').read().split('\n'); E = [i for i, l in enumerate(L) if l.startswith('E')]
x, y = L[E[0]].split(), L[E[3]].split(); x[-1], y[-1] = y[-1], x[-1]; L[E[0]], L[E[3]] = ' '.join(x), ' '.join(y)
open('bad.tmp', 'w').write('\n'.join(L))
r2 = subprocess.run(['./build', 'bad.tmp', '20000', '1'], capture_output=True, text=True, timeout=600)
print('control 2 (two boundaries exchanged):', 'LABELLED, wrong' if r2.returncode == 0 else 'refused, as it must be')
# 3. a certificate made for far end 0.3, asked for 0.7, must not give a labelling
subprocess.run(['python3', 'make.py', '0.3', '0.4', '0.3', 'cert.tmp'], check=True, capture_output=True)
t = open('cert.tmp').read(); i = t.index('\nA '); a = t[i+1:].split(); a[3] = '0.7'
open('bad.tmp', 'w').write(t[:i+1] + ' '.join(a) + '\n')
r3 = subprocess.run(['./build', 'bad.tmp', '20000', '1'], capture_output=True, text=True, timeout=600)
print('control 3 (wrong asked place):', 'LABELLED, wrong' if r3.returncode == 0 else 'refused, as it must be')
sys.exit(int(found or r2.returncode == 0 or r3.returncode == 0))

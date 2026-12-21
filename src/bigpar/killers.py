# killers.py NMAX: the killer trees of src/mine/universal.py with two spares put on (i) their middle dot 0 and (ii) the last dot; "v y edges" lines
import subprocess, sys
for l in subprocess.run([sys.executable, '../mine/universal.py', '70'], capture_output=True, text=True).stdout.splitlines():
    k, n, t = l.split('\t'); n = int(n)
    if n + 2 <= int(sys.argv[1]):
        for v in (0, n - 1): print(v, -1, t, f'{v}-{n} {v}-{n+1}')

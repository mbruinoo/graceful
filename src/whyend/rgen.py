# rgen.py KIND N COUNT SEED MODE J: rooted test cases "v y edges". MODE h1: a tree on N dots, v random among dots with a leaf child, y = -1
# MODE last: a tree on N-J dots, J extra leaves put on a random dot v, y a random leaf that is not one of them.  MODE any: v any dot, y = -1
import sys, random, subprocess, os
kind, N, C, S, mode, J = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5], int(sys.argv[6]); R = random.Random(int(S) + 7)
base = N - J if mode == 'last' else N
here = os.path.dirname(os.path.abspath(__file__))
for l in subprocess.run([sys.executable, here + '/../bigbuild/gen.py', kind, str(base), C, S], capture_output=True, text=True).stdout.splitlines():
    E = [tuple(map(int, e.split('-'))) for e in l.split()]; adj = [[] for _ in range(N)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    if mode == 'h1': v = R.choice([v for v in range(base) if any(len(adj[u]) == 1 for u in adj[v])]); y = -1
    elif mode == 'any': v = R.randrange(base); y = -1
    else:
        v = R.randrange(base)
        y = R.choice([u for u in range(base) if len(adj[u]) == 1 and u != v]); E += [(v, base + i) for i in range(J)]
    print(v, y, ' '.join(f'{a}-{b}' for a, b in E))

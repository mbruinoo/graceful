# gen.py : tree families for dfind.  Output lines "<tag> a-b a-b ..." (vertices 0..n-1).
#   python3 gen.py path N                 path on N vertices
#   python3 gen.py spider A,B,C,...       spider, centre 0, legs of the given lengths (edges)
#   python3 gen.py spiders3 N             every 3-leg spider on N vertices (legs a <= b <= c, a+b+c = N-1)
#   python3 gen.py spiders3r N COUNT SEED random 3-leg spiders on N vertices
#   python3 gen.py binary N               first N vertices of the complete binary tree in BFS order
#   python3 gen.py cater N COUNT SEED     random caterpillars: spine length uniform in [N/4, N/2], leaves
#                                         spread uniformly at random over the spine
#   python3 gen.py thin|prufer|leafy N COUNT SEED   via ../large2/gen_large.py (same samplers)
import sys, random, subprocess, os

def out(tag, E): print(tag, ' '.join(f'{a}-{b}' for a, b in E))

def spider(legs):
    E = []; nxt = 1
    for L in legs:
        prev = 0
        for _ in range(L): E.append((prev, nxt)); prev = nxt; nxt += 1
    return E

fam = sys.argv[1]
if fam == 'path':
    N = int(sys.argv[2]); out(f'path{N}', [(i, i + 1) for i in range(N - 1)])
elif fam == 'spider':
    legs = list(map(int, sys.argv[2].split(','))); out('sp' + '_'.join(map(str, legs)), spider(legs))
elif fam == 'spiders3':
    N = int(sys.argv[2])
    for a in range(1, N):
        for b in range(a, N):
            c = N - 1 - a - b
            if c < b: continue
            out(f'sp{a}_{b}_{c}', spider([a, b, c]))
elif fam == 'spiders3r':
    N, C, S = map(int, sys.argv[2:5]); R = random.Random(S * 1000003 + N)
    for i in range(C):
        a, b = sorted(R.sample(range(1, N - 1), 2)); legs = sorted([a, b - a, N - 1 - b])
        out(f'sp{legs[0]}_{legs[1]}_{legs[2]}', spider(legs))
elif fam == 'binary':
    N = int(sys.argv[2]); out(f'bin{N}', [((i - 1) // 2, i) for i in range(1, N)])
elif fam == 'cater':
    N, C, S = map(int, sys.argv[2:5]); R = random.Random(S * 1000003 + N)
    for i in range(C):
        k = R.randint(N // 4, N // 2)
        E = [(j, j + 1) for j in range(k - 1)]
        for v in range(k, N): E.append((R.randrange(k), v))
        out(f'cater{N}_{i}_k{k}', E)
else:
    here = os.path.dirname(os.path.abspath(__file__))
    subprocess.run([sys.executable, os.path.join(here, '..', 'large2', 'gen_large.py')] + sys.argv[1:], check=True)

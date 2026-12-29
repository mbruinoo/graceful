# sweep.py: LONG_ARMS_7.md. Random lengths and places, every tree built and tested.  usage: python3 sweep.py count n seed
import random, subprocess, sys, time
count, n, seed = map(int, sys.argv[1:4]); rng = random.Random(seed); good = 0; bad = []
for i in range(count):
    while True:
        a, s = rng.uniform(.1, .8), rng.uniform(.1, .8)
        if a + s <= .9: break
    f = rng.choice([0, 1, rng.random(), rng.random(), rng.uniform(0, .07), rng.uniform(.93, 1)])
    subprocess.run(['python3', 'make.py', str(a), str(s), str(f), 'cert.tmp'], check=True, capture_output=True)
    t = time.time()
    try:
        r = subprocess.run(['./build', 'cert.tmp', str(n), str(i)], capture_output=True, text=True, timeout=60)
        if r.returncode == 0: good += 1
        else: bad.append(i); print('case', i, a, s, f, r.stdout.strip()[-200:], flush=True)
    except subprocess.TimeoutExpired:
        bad.append(i); print('case', i, a, s, f, 'no answer in 60 s', flush=True)
    if time.time() - t > 10: print('case', i, 'took %.0f s' % (time.time()-t), flush=True)
    if i % 25 == 24: print('  so far %d of %d' % (good, i+1), flush=True)
print('%d random trees of %d nodes: %d alpha-labellings with the far end on the asked place; cases without one %s' % (count, n, good, bad))

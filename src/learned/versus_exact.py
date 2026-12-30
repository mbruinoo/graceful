"""the setter's trees against the exact solver: is there a start from which a win is guaranteed? python3 versus_exact.py setter.pt n count"""
import sys, os, subprocess, random
import torch
from setter import grow, policy
from play import Tree
torch.set_num_threads(1)
s = policy(); s.load_state_dict(torch.load(sys.argv[1]))
n, count = int(sys.argv[2]), int(sys.argv[3])
torch.manual_seed(n)
def canon(t, b):
    return "(" + "".join(sorted(canon(t, c) for c in t.kids(b))) + ")"
texts, owner = [], []
for g in range(count):
    t = Tree(grow(s, n, False)[0])
    for c in sorted({canon(t, (v, -1)) for v in range(n)}):
        texts.append(f"{n-1} 1 0 1 0 0 1 {c}")
        owner.append(g)
env = dict(os.environ, ANYSTART="1", STEM="1", KIND="1", EVAL="1", SAMPLES="0", SEED="0")
lab = subprocess.run(["./gen", "2", str(n)], input="\n".join(texts) + "\n", capture_output=True, text=True, env=env, check=True).stdout.split()
assert len(lab) == len(texts)
won = {o for o, v in zip(owner, lab) if v == "1"}
print(f"n {n}: the exact solver finishes {len(won)} of {count} setter trees")

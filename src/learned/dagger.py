"""positions the model itself visits, labelled by the exact solver. python3 dagger.py net.pt width layers n trees out.pt"""
import sys, random, subprocess, os
import numpy as np, torch
from model import Data, Net
from play import Player, Tree, random_tree

torch.set_num_threads(1)
path, w, layers, n, count, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
net = Net(w, layers)
net.load_state_dict(torch.load(path))
net.eval()
rng = random.Random(1000 + n)
seen, texts, states = set(), [], []


class Record(Tree):
    def canon(self, b):
        return "(" + "".join(sorted(self.canon(c) for c in self.kids(b))) + ")"

    def state(self, n, l, used, waiting, sel=-1):
        s = super().state(n, l, used, waiting, sel)
        parts = [f"{l} {used} {sel} {len(waiting)}"]
        for x, shown, what in waiting:
            branches = what if shown else [what]
            parts.append(f"{x} {int(shown)} {len(branches)} " + " ".join(self.canon(c) for c in branches))
        text = " ".join(parts)
        if waiting and text not in seen and l < n - 1:
            seen.add(text)
            texts.append(text)
            states.append(s)
        return s


class Explore(Player):
    """follows the model, sometimes not, so that play goes past its first mistake"""

    def scores(self, ss):
        return [v + self.rng.gauss(0, 1.5) for v in super().scores(ss)]


player = Explore(net, rng)
import os
if os.environ.get("SETTER"):  # trees grown by a setter
    from setter import grow, policy
    torch.manual_seed(n)
    st = policy(); st.load_state_dict(torch.load(os.environ["SETTER"]))
    make = lambda: grow(st, n, False)[0]
else:
    make = lambda: random_tree(n, rng)
for _ in range(count):
    player.play(Record(make()), n, 3 * n)
env = dict(os.environ, ANYSTART="1", STEM="1", KIND="1", EVAL="1", SAMPLES="0", SEED="0")
res = subprocess.run(["./gen", "2", str(n)], input="\n".join(texts) + "\n", capture_output=True, text=True, env=env, check=True).stdout.split()
assert len(res) == len(states), (len(res), len(states))
Data((s, int(v)) for s, v in zip(states, res)).save(out)
print(n, len(states), "won share %.3f" % (sum(map(int, res)) / len(res)))

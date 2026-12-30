"""which groups of facts the player leans on: shuffle one group across positions and see the accuracy fall.
python3 ablate.py datadir net.pt width layers"""
import sys, numpy as np, torch
from model import Data, Net
torch.set_num_threads(1)
D, path, w, layers = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
net = Net(w, layers); net.load_state_dict(torch.load(path)); net.eval()
d = Data.load(f"{D}/te18.pt")
d.y = d.y[:20000]; d.G = d.G[:20000]; d.ioff = d.ioff[:20001]
d.I = d.I[: d.ioff[-1]]; d.coff = d.coff[: d.ioff[-1] + 1]; d.C = d.C[: d.coff[-1]]
rng = np.random.default_rng(0)

def acc():
    hit = 0
    with torch.no_grad():
        for a in range(0, len(d), 4000):
            x, y = d.batch(np.arange(a, min(len(d), a + 4000)))
            hit += int(((net(*x) > 0) == (y > 0.5)).sum())
    return hit / len(d)

full = acc()
print("nothing shuffled %.4f" % full)
groups = [("lengths left (l)", "G", [0, 1, 2]), ("dead test", "G", [3]), ("number waiting", "G", [4, 5]), ("runs of free numbers", "G", list(range(6, 48))),
          ("shown / chosen flags", "I", [0, 1]), ("where a waiting number sits", "I", list(range(2, 10))), ("what lies l away (in a run, how deep)", "I", list(range(10, 36))),
          ("size of the branch", "I", list(range(36, 40))), ("stem length", "I", list(range(40, 44))), ("name", "I", list(range(44, 48))), ("number of children", "I", list(range(48, 52))),
          ("child size", "C", list(range(0, 4))), ("child stem", "C", list(range(4, 8))), ("child name", "C", list(range(8, 12))), ("grandchildren", "C", list(range(12, 28)))]
for name, which, cols in groups:
    t = getattr(d, which)
    old = t.clone()
    t[:, cols] = old[torch.from_numpy(rng.permutation(len(t)))][:, cols]
    print("%-42s %.4f  (falls %.4f)" % (name, (a := acc()), full - a), flush=True)
    setattr(d, which, old)

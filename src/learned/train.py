"""python3 train.py datadir width layers epochs: learn on 10..16 nodes, test on 17, 18, 19. Width 0 = a straight line."""
import sys, time, json
import numpy as np, torch
from torch import nn
from model import Data, Net, GD, ID, CD

torch.set_num_threads(int(sys.argv[5]) if len(sys.argv) > 5 else 4)
torch.manual_seed(1)
D, w, layers, epochs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
parts = [Data.load(f"{D}/tr{n}.pt") for n in range(10, 17)]
# hold back the end of each training size for the same-size score
def cut(d, a, b):
    idx = np.arange(a, b)
    ir, _ = Data.gather(d.ioff, idx)
    cr, _ = Data.gather(d.coff, ir)
    e = Data.__new__(Data)
    e.G, e.y, e.I, e.C = d.G[a:b], d.y[a:b], d.I[ir], d.C[cr]
    e.ioff = d.ioff[a:b + 1] - d.ioff[a]
    e.coff = d.coff[ir[0]:ir[-1] + 2] - d.coff[ir[0]]
    return e
held = [cut(p, len(p) - 10000, len(p)) for p in parts]
import os
extra = [Data.load(f"{D}/{k}{n}.pt") for k in os.environ.get("EXTRA", "dg").split() for n in (range(10, 17) if k == "dg" else range(10, 15))] if os.environ.get("DG") else []  # its own mistakes, three times over
train = Data.join([cut(p, 0, len(p) - 10000) for p in parts] + extra * 3)
del extra
del parts
tests = {"10-16": Data.join(held)}
for n in (17, 18, 19):
    tests[str(n)] = Data.load(f"{D}/te{n}.pt")


class Linear(nn.Module):
    def __init__(self):
        super().__init__()
        self.f = nn.Linear(GD + 2 * ID + 2 * CD, 1)

    def forward(self, G, I, C, iowner, cowner):
        item = iowner[cowner]
        s = torch.zeros(len(G), ID).index_add_(0, iowner, I)
        sel = torch.zeros(len(G), ID).index_add_(0, iowner, I * I[:, 1:2])
        c = torch.zeros(len(G), CD).index_add_(0, item, C)
        cs = torch.zeros(len(G), CD).index_add_(0, item, C * I[cowner, 1:2])
        return self.f(torch.cat([G, s / 4, sel, c / 8, cs / 4], 1))[:, 0]


net = Linear() if w == 0 else Net(w, layers)
if os.environ.get("DG"):
    net.load_state_dict(torch.load(os.environ.get("INIT", f"{D}/net{w}x{layers}.pt")))  # start from the first model
params = sum(p.numel() for p in net.parameters())
B = 1024
steps = epochs * (len(train) // B)
opt = torch.optim.AdamW(net.parameters(), lr=1e-3, weight_decay=0.01)
sched = torch.optim.lr_scheduler.OneCycleLR(opt, (3e-3 if w <= 64 else 1.5e-3) / (3 if os.environ.get("DG") else 1), total_steps=steps, pct_start=0.1)
loss_fn = nn.BCEWithLogitsLoss()


def score():
    out = {}
    net.eval()
    with torch.no_grad():
        for k, d in tests.items():
            hit = []
            for a in range(0, len(d), 4096):
                x, y = d.batch(np.arange(a, min(len(d), a + 4096)))
                hit.append((net(*x) > 0) == (y > 0.5))
            out[k] = round(float(torch.cat(hit).float().mean()), 4)
    net.train()
    return out


rng = np.random.default_rng(1)
t0 = time.time()
done = 0
for ep in range(epochs):
    perm = rng.permutation(len(train))
    for a in range(0, len(train) - B + 1, B):
        x, y = train.batch(perm[a:a + B])
        loss = loss_fn(net(*x), y)
        opt.zero_grad()
        loss.backward()
        opt.step()
        sched.step()
    res = score()
    print(json.dumps(dict(width=w, layers=layers, params=params, epoch=ep + 1, seconds=int(time.time() - t0), **res)), flush=True)
    torch.save(net.state_dict(), f"{D}/net{w}x{layers}{'dg' if os.environ.get('DG') else ''}.pt")

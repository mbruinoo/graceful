"""every saved player on the larger 19-node test. python3 rescore.py datadir"""
import sys, numpy as np, torch
from model import Data, Net
torch.set_num_threads(3)
D = sys.argv[1]
d = Data.load(f"{D}/te19b.pt")
for w, layers in ((4, 2), (8, 2), (16, 2), (32, 2), (64, 2), (128, 2), (256, 2), (512, 3)):
    net = Net(w, layers); net.load_state_dict(torch.load(f"{D}/net{w}x{layers}.pt")); net.eval()
    hit = 0
    with torch.no_grad():
        for a in range(0, len(d), 4000):
            x, y = d.batch(np.arange(a, min(len(d), a + 4000)))
            hit += int(((net(*x) > 0) == (y > 0.5)).sum())
    print(w, sum(p.numel() for p in net.parameters()), round(hit / len(d), 4), len(d), flush=True)

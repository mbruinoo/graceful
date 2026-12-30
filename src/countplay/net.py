"""The model of any size: the network of src/learned (shown whole branches) plus the few-number facts. G = its output,
trained so that softmax(G) over the moves from a won position is close to F_child / F (the exact share of ways).
python3 net.py data|train|... (see bottom)"""
import sys, pickle, random, time, json, math
import numpy as np, torch
from torch import nn
from common import *
from feats import facts, NAMES
import model as M

NF = len(NAMES)
SCALE = np.array([1 / 20, 1 / 40, 1 / 40, .5, .5, .5, 1 / 8, .5, .5, 1 / 4, 1 / 4, 1 / 8, 1 / 2, 1 / 20, 1 / 20, 1 / 60, .5], np.float32)


def state(t, n, pos):
    used, w = pos
    return t.state(n, n - bin(used).count("1"), used, [(x, True, list(br)) for x, br in w])


def featurise(t, n, pos):
    g, I, C = M.features(state(t, n, pos))
    return (np.array(g + list(np.array(facts(t, n, pos)[0], np.float32) * SCALE), np.float32), np.array(I, np.float32),
            [np.array(c, np.float32).reshape(-1, M.CD) for c in C])


class Net(M.Net):
    def __init__(self, w=96, layers=2):
        super().__init__(w, layers)
        self.head = M.mlp(M.GD + NF + 3 * w, 2 * w, layers, 1)


def pack(feats):
    G = torch.from_numpy(np.stack([f[0] for f in feats]))
    I = np.concatenate([f[1] for f in feats])
    iown = np.repeat(np.arange(len(feats)), [len(f[1]) for f in feats])
    kids = [c for f in feats for c in f[2]]
    cown = np.repeat(np.arange(len(kids)), [len(c) for c in kids])
    return G, torch.from_numpy(I), torch.from_numpy(np.concatenate(kids)), torch.from_numpy(iown), torch.from_numpy(cown)


class Sets:
    """sibling sets as flat arrays"""

    def __init__(self, sets):
        G, I, C, nI, nC, size, P, mult, F = [], [], [], [], [], [], [], [], []
        for s in sets:
            t = Tree(s["adj"])
            for q in s["kids"]:
                g, it, ch = featurise(t, s["n"], q)
                G.append(g)
                I.append(it)
                nI.append(len(it))
                nC += [len(c) for c in ch]
                C += ch
            f = np.array(s["F"]) * np.array(s["mult"])
            size.append(len(f))
            P += list(f / f.sum())
            mult += s["mult"]
            F += s["F"]
        self.G, self.I, self.C = torch.from_numpy(np.stack(G)), torch.from_numpy(np.concatenate(I)), torch.from_numpy(np.concatenate(C))
        self.ioff, self.coff = np.cumsum([0] + nI), np.cumsum([0] + nC)
        self.soff = np.cumsum([0] + size)
        self.P, self.mult, self.F = torch.tensor(P, dtype=torch.float32), torch.tensor(mult, dtype=torch.float32), np.array(F)

    @classmethod
    def join(cls, parts):
        d = cls.__new__(cls)
        for k in ("G", "I", "C", "P", "mult"):
            setattr(d, k, torch.cat([getattr(p, k) for p in parts]))
        d.F = np.concatenate([p.F for p in parts])
        for k in ("ioff", "coff", "soff"):
            off, a = [np.array([0])], 0
            for p in parts:
                off.append(getattr(p, k)[1:] + a)
                a += getattr(p, k)[-1]
            setattr(d, k, np.concatenate(off))
        return d

    def batch(self, ids):
        rows, own = M.Data.gather(self.soff, ids)
        ir, iown = M.Data.gather(self.ioff, rows)
        cr, cown = M.Data.gather(self.coff, ir)
        x = (self.G[rows], self.I[ir], self.C[cr], torch.from_numpy(iown), torch.from_numpy(cown))
        return x, torch.from_numpy(own), rows

    def __len__(self):
        return len(self.soff) - 1


def loss_and_score(net, d, ids):
    x, own, rows = d.batch(ids)
    z = net(*x) + d.mult[rows].log()
    top = torch.full((len(ids),), -1e9).scatter_reduce(0, own, z.detach(), "amax")
    lse = torch.zeros(len(ids)).index_add_(0, own, (z - top[own]).exp()).log() + top
    return -(d.P[rows] * (z - lse[own])).sum() / len(ids), z.detach(), own, rows


def measure(net, d):
    """share of sets where the top move can be finished; mean share of the best child's F"""
    net.eval()
    hit, share = [], []
    with torch.no_grad():
        for a in range(0, len(d), 512):
            ids = np.arange(a, min(len(d), a + 512))
            _, z, own, rows = loss_and_score(net, d, ids)
            z = z.numpy() - d.mult[rows].log().numpy()
            F = d.F[rows]
            off = np.cumsum([0] + list(np.bincount(own.numpy())))
            for i, j in zip(off[:-1], off[1:]):
                k = i + np.argmax(z[i:j])
                hit.append(F[k] > 0)
                share.append(F[k] / F[i:j].max())
    net.train()
    return round(float(np.mean(hit)), 4), round(float(np.mean(share)), 4)


if __name__ == "__main__":
    S = os.environ["S"]
    what = sys.argv[1]
    torch.manual_seed(1)
    if what == "data":  # python3 net.py data out in.pkl
        Sets_ = Sets(pickle.load(open(sys.argv[3], "rb")))
        d = {k: getattr(Sets_, k) for k in ("G", "I", "C", "P", "mult", "F", "ioff", "coff", "soff")}
        torch.save(d, sys.argv[2], pickle_protocol=4)
    if what == "train":  # python3 net.py train out.pt epochs init|- data...
        torch.set_num_threads(4)

        def load(p):
            d = Sets.__new__(Sets)
            d.__dict__.update(torch.load(p, weights_only=False))
            return d
        train = Sets.join([load(p) for p in sys.argv[5:]])
        test = load(S + "/d_test.pt")
        net = Net(int(os.environ.get("W", 96)))
        epochs, out = int(sys.argv[3]), sys.argv[2]
        if sys.argv[4] != "-":
            net.load_state_dict(torch.load(sys.argv[4]))
        B = 384
        steps = epochs * (len(train) // B)
        opt = torch.optim.AdamW(net.parameters(), lr=1e-3, weight_decay=0.01)
        sch = torch.optim.lr_scheduler.OneCycleLR(opt, 3e-3 if sys.argv[4] == "-" else 1e-3, total_steps=steps, pct_start=.1)
        rng, t0 = np.random.default_rng(1), time.time()
        print("sets", len(train), "children", len(train.F), "weights", sum(p.numel() for p in net.parameters()), flush=True)
        for ep in range(epochs):
            perm = rng.permutation(len(train))
            for a in range(0, len(train) - B + 1, B):
                if os.environ.get("REG"):  # fit log(F + 1/2) itself
                    x, own, rows = train.batch(perm[a:a + B])
                    loss = ((net(*x) - torch.from_numpy(np.log(train.F[rows] + .5)).float()) ** 2).mean()
                else:
                    loss = loss_and_score(net, train, perm[a:a + B])[0]
                opt.zero_grad()
                loss.backward()
                opt.step()
                sch.step()
            torch.save(net.state_dict(), out)
            if os.environ.get("REG"):
                x, own, rows = test.batch(np.arange(len(test)))
                with torch.no_grad():
                    z = net(*x).numpy()
                print("  error in log F, root mean square:", round(float(np.sqrt(np.mean((z - np.log(test.F[rows] + .5)) ** 2))), 3), "spread", round(float(np.std(np.log(test.F[rows] + .5))), 3), flush=True)
            print(ep + 1, int(time.time() - t0), "s test(16 nodes): top move finishable, share of best", measure(net, test), flush=True)

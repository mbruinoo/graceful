"""Features and model for the learned player. A state is (n, l, used, items); an item is (x, shown, chosen, me, children),
me = (size, stem, name) of its branch (size of what is left to place, if shown), a child = (size, stem, name, and for a shown
item four numbers on the grandchildren). Every number is given both against n and as a small count, so nothing names n."""
import numpy as np
import torch
from torch import nn


def num(v, n):
    return [v / n, min(v, 8) / 8, min(v, 2) / 2, (v % 2) * 1.0]


def kind1(k):
    return [1.0 * (k == 1), 1.0 * (k == 2), 1.0 * (k == 3), 1.0 * (k == 0)]


def runs_of(n, used):
    out, v = [], 0
    while v < n:
        if used >> v & 1:
            v += 1
            continue
        a = v
        while v < n and not used >> v & 1:
            v += 1
        out.append((a, v - 1))
    return out


def dead(n, l, used, items):
    """the necessary test of MICRO.md: some unused length can no longer be drawn"""
    free = ~used & ((1 << n) - 1)
    ends = free
    for it in items:
        ends |= 1 << it[0]
    return any(not free & ((ends << d) | (ends >> d)) for d in range(1, l + 1))


def features(state):
    n, l, used, items = state
    R = runs_of(n, used)
    glob = [l / n, (l % 2) * 1.0, min(l, 8) / 8, 1.0 * dead(n, l, used, items), min(len(items), 6) / 6, 1.0 * any(i[2] for i in items)]
    for k in range(3):
        if k < len(R):
            a, b = R[k]
            glob += [1.0] + num(a, n) + num(n - 1 - b, n) + num(b - a + 1, n) + [1.0 * (b - a + 1 == max(y - x + 1 for x, y in R))]
        else:
            glob += [0.0] * 14
    I, C = [], []
    for x, shown, sel, me, kids in items:
        f = [shown * 1.0, sel * 1.0] + num(x, n) + num(n - 1 - x, n)
        for y in (x + l, x - l):
            run = next(((k, a, b) for k, (a, b) in enumerate(R) if a <= y <= b), None)
            if run is None:
                f += [0.0] * 13
            else:
                k, a, b = run
                f += [1.0, 1.0 * (k == 0), 1.0 * (k == 1), 1.0 * (k == 2)] + num(y - a, n) + num(b - y, n) + [min(y - a, b - y, 3) / 3]
        f += num(me[0], n) + num(me[1], n) + kind1(me[2]) + num(len(kids), n)
        I.append(f)
        rows = []
        for c in kids:
            s, t, k, ns, ss, nl, mx = c
            rows.append(num(s, n) + num(t, n) + kind1(k) + num(ns, n) + num(ss, n) + num(nl, n) + num(mx, n))
        C.append(rows)
    return glob, I, C


GD, ID, CD = 6 + 3 * 14, 2 + 8 + 26 + 4 + 4 + 4 + 4, 4 + 4 + 4 + 16


def parse(line):
    a = list(map(int, line.split()))
    n, l, used, label, m = a[:5]
    p, items = 5, []
    for _ in range(m):
        x, shown, sel, s, t, k, nk = a[p:p + 7]
        p += 7
        kids = [tuple(a[p + 7 * j:p + 7 * j + 7]) for j in range(nk)]
        p += 7 * nk
        items.append((x, shown, sel, (s, t, k), kids))
    return (n, l, used, items), label


class Data:
    """flat arrays: rows of items and children with their offsets"""

    def __init__(self, states):
        G, I, C, ioff, coff, y = [], [], [], [0], [0], []
        for state, label in states:
            g, it, ch = features(state)
            G.append(g)
            y.append(label)
            for f, rows in zip(it, ch):
                I.append(f)
                C.extend(rows)
                coff.append(len(C))
            ioff.append(len(I))
        self.G = torch.tensor(np.array(G, np.float32))
        self.I = torch.tensor(np.array(I, np.float32))
        self.C = torch.tensor(np.array(C, np.float32).reshape(-1, CD))
        self.ioff, self.coff = np.array(ioff), np.array(coff)
        self.y = torch.tensor(np.array(y, np.float32))

    def save(self, path):
        torch.save((self.G, self.I, self.C, self.ioff, self.coff, self.y), path)

    @classmethod
    def load(cls, path):
        d = cls.__new__(cls)
        d.G, d.I, d.C, d.ioff, d.coff, d.y = torch.load(path, weights_only=False)
        return d

    @classmethod
    def join(cls, parts):
        d = cls.__new__(cls)
        d.G, d.I, d.C, d.y = (torch.cat([getattr(p, k) for p in parts]) for k in "GICy")
        ioff, coff, a, b = [0], [0], 0, 0
        for p in parts:
            ioff.append(p.ioff[1:] + a)
            coff.append(p.coff[1:] + b)
            a += p.ioff[-1]
            b += p.coff[-1]
        d.ioff = np.concatenate([np.atleast_1d(x) for x in ioff])
        d.coff = np.concatenate([np.atleast_1d(x) for x in coff])
        return d

    def __len__(self):
        return len(self.y)

    @staticmethod
    def gather(off, idx):
        """rows off[i]:off[i+1] for every i in idx, and which position in idx each belongs to"""
        start, length = off[idx], off[idx + 1] - off[idx]
        owner = np.repeat(np.arange(len(idx)), length)
        rows = np.arange(length.sum()) - np.repeat(np.cumsum(length) - length, length) + np.repeat(start, length)
        return rows, owner

    def batch(self, idx):
        ir, iowner = self.gather(self.ioff, idx)
        cr, cowner = self.gather(self.coff, ir)
        return (self.G[idx], self.I[ir], self.C[cr], torch.from_numpy(iowner), torch.from_numpy(cowner)), self.y[idx]


def mlp(a, w, layers, out):
    seq = []
    for _ in range(layers):
        seq += [nn.Linear(a, w), nn.ReLU()]
        a = w
    seq.append(nn.Linear(a, out))
    return nn.Sequential(*seq)


class Net(nn.Module):
    def __init__(self, w, layers=2):
        super().__init__()
        e = max(4, w // 2)
        self.child = mlp(CD, e, 1, e)
        self.item = mlp(ID + 2 * e, w, layers, w)
        self.head = mlp(GD + 3 * w, 2 * w, layers, 1)

    def forward(self, G, I, C, iowner, cowner):
        e = self.child[-1].out_features
        c = torch.relu(self.child(C))
        cs = torch.zeros(len(I), e).index_add_(0, cowner, c)
        cm = torch.zeros(len(I), e).scatter_reduce(0, cowner[:, None].expand(-1, e), c, "amax", include_self=True)
        it = torch.relu(self.item(torch.cat([I, cs / 4, cm], 1)))
        w = it.shape[1]
        s = torch.zeros(len(G), w).index_add_(0, iowner, it)
        m = torch.zeros(len(G), w).scatter_reduce(0, iowner[:, None].expand(-1, w), it, "amax", include_self=True)
        sel = torch.zeros(len(G), w).index_add_(0, iowner, it * I[:, 1:2])
        return self.head(torch.cat([G, s / 4, m, sel], 1))[:, 0]

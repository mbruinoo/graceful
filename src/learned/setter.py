"""The problem-setter: grows a tree one node at a time and is rewarded when the learned player cannot finish it without
taking a move back. Its choice of where to hang the next node reads eight plain facts about each node. It is a tree grower,
not the branch revealer of the game. python3 setter.py player.pt width layers n steps out.pt"""
import sys, random
import numpy as np, torch
from torch import nn
from model import Net
from play import Player, Tree

FACTS = ["is a leaf", "neighbours (up to 8)", "is the busiest node", "leaf neighbours (up to 6)",
         "distance from first node", "added just now", "age", "share of tree built"]


def facts(adj, depth, n):
    top = max(len(a) for a in adj)
    out = []
    for v, a in enumerate(adj):
        leaves = sum(1 for w in a if len(adj[w]) == 1)
        out.append([1.0 * (len(a) == 1), min(len(a), 8) / 8, 1.0 * (len(a) == top), min(leaves, 6) / 6,
                    min(depth[v], 5) / 5, 1.0 * (v == len(adj) - 1), v / n, len(adj) / n])
    return torch.tensor(out)


def policy():
    return nn.Sequential(nn.Linear(8, 24), nn.ReLU(), nn.Linear(24, 1))


def grow(net, n, learn=True, temp=1.0):
    adj, depth, logp, ent = [[1], [0]], [0, 1], 0.0, 0.0
    while len(adj) < n:
        with torch.set_grad_enabled(learn):
            score = net(facts(adj, depth, n))[:, 0] / temp
            p = torch.log_softmax(score, 0)
            v = int(torch.multinomial(p.exp(), 1))
        logp = logp + p[v]
        ent = ent - (p.exp() * p).sum()
        adj[v].append(len(adj))
        adj.append([v])
        depth.append(depth[v] + 1)
    return adj, logp, ent / (n - 2)


def lost(player, adj, n):
    return not player.play(Tree(adj), n, None)


if __name__ == "__main__":
    torch.set_num_threads(1)
    path, w, layers, n, steps, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    torch.manual_seed(0)
    p = Net(w, layers)
    p.load_state_dict(torch.load(path))
    p.eval()
    player, net = Player(p, random.Random(0)), policy()
    opt = torch.optim.Adam(net.parameters(), lr=0.02)
    base = 0.5
    for step in range(steps):
        batch = [grow(net, n) for _ in range(48)]
        r = [float(lost(player, a, n)) for a, _, _ in batch]
        rate = sum(r) / len(r)
        loss = -sum((x - base) * lp + 0.02 * e for x, (_, lp, e) in zip(r, batch)) / len(r)
        opt.zero_grad()
        loss.backward()
        opt.step()
        base = 0.8 * base + 0.2 * rate
        if step % 10 == 0:
            print(step, "player loses %.2f" % rate, flush=True)
            torch.save(net.state_dict(), out)
    torch.save(net.state_dict(), out)

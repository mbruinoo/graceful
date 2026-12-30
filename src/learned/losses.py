"""Where does the learned player first go wrong? Play without take-backs, then let the exact solver judge every choice made.
python3 losses.py net.pt width layers n trees"""
import sys, random, subprocess, os, json
from collections import Counter
import numpy as np, torch
from model import Net, runs_of
from play import Player, Tree, random_tree

torch.set_num_threads(1)
path, w, layers, n, count = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
net = Net(w, layers)
net.load_state_dict(torch.load(path))
net.eval()
player = Player(net, random.Random(0))
rng = random.Random(n)


def canon(tree, b):
    return "(" + "".join(sorted(canon(tree, c) for c in tree.kids(b))) + ")"


def text(tree, l, used, waiting, sel):
    parts = [f"{l} {used} {sel} {len(waiting)}"]
    for x, shown, what in waiting:
        br = what if shown else [what]
        parts.append(f"{x} {int(shown)} {len(br)} " + " ".join(canon(tree, c) for c in br))
    return " ".join(parts)


def solve(texts):
    env = dict(os.environ, ANYSTART="1", STEM="1", KIND="1", EVAL="1", SAMPLES="0", SEED="0")
    out = subprocess.run(["./gen", "2", str(n)], input="\n".join(texts) + "\n", capture_output=True, text=True, env=env, check=True).stdout.split()
    assert len(out) == len(texts)
    return [int(v) for v in out]


games, texts = [], []


def ask(t):
    texts.append(t)
    return len(texts) - 1


for _ in range(count):
    tree = Tree(random_tree(n, rng))
    roots = [(v, -1) for v in range(n)]
    first = player.scores([tree.state(n, n - 1, 1, [(0, False, r)]) for r in roots])
    best = int(np.argmax(first))
    g = dict(starts=[ask(text(tree, n - 1, 1, [(0, False, r)], 0)) for r in roots], best=best, steps=[], done=False)
    l, used, waiting = n - 1, 1, [(0, False, roots[best])]
    while True:
        if len(waiting) > 1:
            pick = player.scores([tree.state(n, l, used, waiting, i) for i in range(len(waiting))])
            i = int(np.argmax(pick))
        else:
            i = 0
        step = dict(pick=[ask(text(tree, l, used, waiting, k)) for k in range(len(waiting))], i=i)
        moves = player.moves(tree, n, l, used, waiting, i)
        x, shown, what = waiting[i]
        step["moves"], info = [], []
        for u, new in moves:
            y = next(v for v in range(n) if (u ^ used) >> v & 1)
            left = [c for t in new if t[0] == x and t[1] for c in t[2]]
            kids = list(what if shown else tree.kids(what))
            for c in left:
                kids.remove(c)
            child = kids[0]
            info.append((tree.info(child)[:3], y))
            step["moves"].append(ask(text(tree, l - 1, u, new, -1)))
        step["info"] = info
        if not moves:
            g["steps"].append(step)
            break
        done = [k for k, m in enumerate(moves) if not m[1]]
        val = [0] * len(moves) if done else player.scores([tree.state(n, l - 1, u, new) for u, new in moves])
        k = done[0] if done else int(np.argmax(val))
        step["k"] = k
        g["steps"].append(step)
        used, waiting = moves[k]
        l -= 1
        if not waiting:
            g["done"] = True
            break
    games.append(g)

lab = solve(texts)
kinds, when, stuck = Counter(), [], 0
decisions = right = 0
for g in games:
    start_ok = any(lab[a] for a in g["starts"])
    assert start_ok, "every tree this size has a winning start"
    if g["done"]:
        lost = None
    else:
        # the first placement after which no win is guaranteed; a node choice is to blame only if no placement of it would do
        lost = None
        for e, s in enumerate(g["steps"]):
            good = [j for j, m in enumerate(s["moves"]) if lab[m]]
            if "k" in s and lab[s["moves"][s["k"]]]:
                continue
            if good:
                mine = s["info"][s["k"]][0]
                lost = ("where the edge goes (right branch, wrong end)" if any(s["info"][j][0] == mine for j in good) else "which branch to attach", e + 1)
            elif any(lab[a_] for a_ in s["pick"]):
                lost = ("which waiting node to work on", e + 1)
            else:
                assert e == 0
                lost = ("the start node", 0)
            break
        assert lost, "a lost game passes through a lost position"
        kinds[lost[0]] += 1
        when.append(lost[1])
    # how often a choice with both right and wrong answers was made rightly
    for s in g["steps"]:
        if "k" in s:
            vals = [lab[m] for m in s["moves"]]
            if any(vals) and not all(vals):
                decisions += 1
                right += vals[s["k"]]
            if not vals[s["k"]]:
                break
won = sum(g["done"] for g in games)
print(json.dumps(dict(n=n, games=len(games), finished=won, edges=n - 1, first_losing_move_median=float(np.median(when)),
                      quartiles=[float(np.percentile(when, 25)), float(np.percentile(when, 75))],
                      kinds={k: round(v / len(when), 3) for k, v in kinds.most_common()},
                      when={str(k): v for k, v in sorted(Counter(when).items())},
                      placement_choices_that_mattered=decisions, made_rightly=round(right / max(decisions, 1), 3),
                      mattering_per_game=round(decisions / len(games), 1))))

#!/usr/bin/env python3
"""Aimed rests (the seed only picks the TREE; the labelling has no random choice).
usage: gen.py mode trees seed [scale]    mode: case2 (section 4 case 2), ef (z bare, v further out), far (long ways and arms), s4 (P odd), k0 (F6 with no pile in W)"""
import sys, random, collections
import rows
from list import STATS, Fail, Tree

MENU = {'0': [], 'leaf': [()], '2leaf': [(), ()], 'p2': [((),)], 'p3': [(((),),)], 'cherry': [((), ())], 'p2p2': [((),), ((),)],
        'leafp2': [(), ((),)], '3p2': [((),), ((),), ((),)], 'cherryL': [(((),), ())], 'deep2': [(((), ()),)], 'fork2': [(((),), ((),))],
        '3leaf': [(), (), ()], 'p2x': [(((),), ((),), ((),))]}
P2 = ((),)                       # a node with one leaf: a 2
U1, U2 = (P2,), (P2, P2)          # a 1 with one 2, with two 2s left over
CASE2 = {'g21': [((P2, ()),)], 'g222': [((P2, P2, P2),)], 'th': [((U1, ()),)], 'th2': [((U2, ()),)], 'r4': [((U1,),)], 'r5': [((U2,),)],
         'deepr4': [((((U1,),), ()),)], 'y2': [((P2, ()),), ((U1,),)]}
MENU.update(CASE2)
def hang(adj, at, spec):
    for sub in spec:
        x = len(adj); adj[x] = [at]; adj[at].append(x); hang(adj, x, sub)
def node(adj, at=None):
    x = len(adj); adj[x] = []
    if at is not None: adj[x].append(at); adj[at].append(x)
    return x

def make(mode, rnd):
    adj = {}
    q = node(adj)
    if mode in ('ef', 'k0'):
        z = node(adj, q); p = node(adj, z); way = [z]
        for _ in range(rnd.randint(1, 5)): way.append(node(adj, way[-1]))
        v = way[-1]
        if mode == 'k0': menu = ['0']*6+['leaf', '2leaf', '3leaf', 'cherry', 'fork2', 'leaf', '2leaf']
        else: menu = ['0']*5+['leaf', 'leaf', '2leaf', 'p2', 'cherry', 'p2p2', 'p3', 'deep2', 'cherryL', '3leaf']
        for x in way[1:]:
            lev = way.index(x) % 2            # 0 top, 1 low
            m = rnd.choice(menu)
            if mode == 'k0' and lev == 0 and m in ('cherry', 'fork2'): m = 'leaf'
            if x == v and not MENU[m]: m = rnd.choice(['leaf', 'cherry' if lev else 'leaf'])
            hang(adj, x, MENU[m])
        if mode == 'ef' and rnd.random() < 0.35:
            for h in (p, q):
                if rnd.random() < 0.6: hang(adj, h, MENU[rnd.choice(['p2', 'p2p2', 'cherry', 'p3'])])
    else:
        way = [q]
        for _ in range(rnd.randint(0, 5)): way.append(node(adj, way[-1]))
        v = way[-1]; s = rnd.choice(way); x = s
        for _ in range(rnd.randint(0, 3)): x = node(adj, x)
        p = node(adj, x)
        menu = ['0']*5+['leaf', '2leaf', 'p2', 'p2', 'p3', 'cherry', 'p2p2', 'leafp2', '3p2', 'deep2', 'fork2', 'cherryL', 'p2x']
        if mode == 's4': menu = ['0']*4+['p2', 'p2', 'p2', 'p2p2', 'p3', 'cherryL', 'deep2', 'fork2', 'leaf', 'p2x', '3p2', 'leafp2']
        if mode == 'case2':
            kind = rnd.choice(list(CASE2))
            for i, x in enumerate(way):
                if i and rnd.random() < 0.6: hang(adj, x, MENU[kind if rnd.random() < 0.8 else rnd.choice(list(CASE2)+['leaf', 'p2'])])
            menu = ['0']*3+['leaf', 'p2', '2leaf']
        for x in list(adj):
            if mode != 'case2' and x not in (p, q) and rnd.random() < 0.6: hang(adj, x, MENU[rnd.choice(menu)])
        for h in (p, q):
            if rnd.random() < 0.25: hang(adj, h, MENU[rnd.choice(menu)])
        if len(adj[v]) < 2 and v not in (p, q): hang(adj, v, [()])
    # a leaf of the rest next to a pile belongs to the pile
    if any(len(adj[x]) == 1 and x not in (p, q) for h in (p, q) for x in adj[h]): return None
    return adj, p, q, v

if __name__ == '__main__':
    mode, trees, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); scale = int(sys.argv[4]) if len(sys.argv) > 4 else 6000
    rnd = random.Random(seed); bad = collections.Counter(); ex = {}; done = 0; t0 = __import__('time').time(); big = 0
    while done < trees and __import__('time').time()-t0 < 500:
        c = make(mode, rnd)
        if not c: continue
        adj, p, q, v = c
        if len(adj) > (40 if mode == 'case2' else 20): continue
        done += 1
        a = scale+rnd.randrange(8); b = scale*rnd.choice([1, 1, 3])+rnd.randrange(8)
        if rnd.random() < 0.5: a, b = b, a
        for mult in (1, 12):
            STATS['now'] = '?'
            try: rows.label(adj, p, q, v, a*mult, b*mult); break
            except Exception as e:
                if mult == 1 and ('windows' in str(e) or 'no free' in str(e)): big += 1; continue
                key = (STATS['now'], type(e).__name__, str(e)[:45]); bad[key] += 1
                if key not in ex or len(adj) < len(ex[key][0]): ex[key] = (adj, p, q, v, a*mult, b*mult)
                break
    print(mode, 'trees', done, 'failed', sum(bad.values()), 'needed larger piles', big)
    for k, n in sorted(bad.items()): print('  ', n, k, ex[k])
    del STATS['now']
    print({k: STATS[k] for k in sorted(STATS)})

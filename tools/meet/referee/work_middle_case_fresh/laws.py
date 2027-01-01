#!/usr/bin/env python3
"""Fresh reader, 1 Jan 2027: the laws of middle_case_B.md section 4, computed exactly (in floats) for a small M.
Part 1: pieces p - l with one contact p - site, numbers z and M-z, common shift e0, own shifts; then the change rule of 4.3.
        Loads compared with (3), (4) and the first claim of (6), each loss with its own count (the small constants of
        the page cannot be met at this size, so delta and omega are not inserted; the exact tallies are).
Part 2: opening windows (4.2): what the loads of numbers and lengths lose is exactly the chance of the marks, for each e0.
Observation only."""
import numpy as np
rng = np.random.default_rng(1)

def part1(M, R, sites, F, used):
    H = M + 1
    F = set(F) | set(sites); used = set(used)
    badnum = np.zeros(H, bool); badnum[list(F)] = True
    badlen = np.zeros(2*M + 5, bool); badlen[0] = True; badlen[list(used)] = True
    mid = np.arange(-(-M//3), 2*M//3 + 1)
    npieces = H // 2
    num0 = np.zeros(M+1); len0 = np.zeros(2*M + 5)
    num1 = np.zeros(M+1); len1 = np.zeros(2*M + 5)
    chp = chl = 0.0
    for a in sites:
        wt = npieces / len(sites)
        off = 2*R; W = M + 1 + 4*R
        J = np.zeros((W, W))                      # joint law of first numbers (p, l)
        Z = np.arange(H)
        for e0 in range(R+1):
            for e1 in range(R+1):
                for e2 in range(R+1):
                    np.add.at(J, (Z+e1-e0+off, M-Z+e2-e0+off), 1.0)
        J *= wt / (H*(R+1)**3)
        ps, ls = np.nonzero(J); w = J[ps, ls]; p = ps-off; l = ls-off
        okp, okl = (p >= 0) & (p <= M), (l >= 0) & (l <= M)
        np.add.at(num0, p[okp], w[okp]); np.add.at(num0, l[okl], w[okl])
        c = p - a; np.add.at(len0, c[c > 0], w[c > 0]); np.add.at(len0, np.abs(p-l), w)
        # change p?
        q = np.clip(p, 0, M)
        bad = ~okp | badnum[q] | (c <= 0) | badlen[np.clip(c, 0, 2*M)]
        legal_p = [y for y in mid if not badnum[y] and not badlen[y-a]]
        chp += w[bad].sum()
        K = np.zeros((M+1, W))                    # joint law of (new p, first l)
        np.add.at(K, (p[~bad], ls[~bad]), w[~bad])
        ml = np.zeros(W); np.add.at(ml, ls[bad], w[bad])
        for y in legal_p: K[y] += ml/len(legal_p)
        num1 += K.sum(1)
        cs = np.arange(M+1) - a
        np.add.at(len1, cs[cs > 0], K.sum(1)[cs > 0])
        larr = np.arange(W) - off
        okl = (larr >= 0) & (larr <= M)
        for y in range(M+1):
            row = K[y]
            if not row.any(): continue
            d = np.abs(larr - y)
            b = ~okl | badnum[np.clip(larr, 0, M)] | badlen[np.clip(d, 0, 2*M)]
            np.add.at(num1, larr[~b], row[~b]); np.add.at(len1, d[~b], row[~b])
            m = row[b].sum(); chl += m
            leg = np.array([x for x in mid if not badnum[x] and not badlen[abs(x-y)]])
            num1[leg] += m/len(leg); np.add.at(len1, np.abs(leg-y), m/len(leg))
    nodes = edges = 2*npieces; be = edges/H; amax = max(sites)
    ok = []
    up = be + 1/(R+1) + 2*amax/(R+1)
    lo = be - 3/(R+1) - 2*amax/(R+1)
    ok.append(num0.max() <= 1 + 1e-9)
    ok.append(len0[1:M+1].max() <= up + 1e-9)
    ok.append(len0[R+1:M-R+1].min() >= lo - 1e-9)
    ok.append(num1[list(F)].max() == 0 and len1[list(used)].max() == 0 and len1[0] == 0 and len1[M+1:].max() == 0)
    ok.append(abs(num1.sum() - nodes) < 1e-6 and abs(len1.sum() - edges) < 1e-6)
    U = len(used)
    per = 4*R/H + 2*(amax+1)/H + 2*len(F)/H + 2*(3*(U+1)/H + 8*(U+1)/H)     # chance of a change at one node
    ok.append(max(chp, chl)/npieces <= per)
    ok.append((num1-num0).max() <= nodes*per*4/H*1.0 + 1e-9)
    ok.append((len1-len0)[1:M+1].max() <= edges*2*per*8/H + 1e-9)
    worst = 0
    other = per - 2*len(F)/H
    for r in range(1, M//5):
        Fr = sum(x < r or x > M-r for x in F)
        loss = (1-lo)*r + R + amax + edges*2*Fr*2/H + 2*other*edges
        got = r - len1[M-r+1:M+1].sum()
        worst = max(worst, got/loss)
        if got > loss + 1e-9: ok.append(False)
    print(f"M={M} R={R} sites={sites} |F|={len(F)} used={U}: all {all(ok)}; change chance {max(chp,chl)/npieces:.4f} <= {per:.4f};"
          f" loss of the r longest at most {worst:.2f} of its tally")
    return all(ok)

def part2(M, R, e0, m0, phi):
    """one leaf window, independent uniform numbers; marks from random rows; parent at a hub on 0 or nowhere"""
    H = M+1
    one = np.zeros(H)
    for e in range(R+1):
        t = np.arange(H)+e-e0; t = t[(t >= 0) & (t <= M)]; one[t] += 1/(H*(R+1))
    low = one.min()*4*H
    pi = np.outer(one, one)
    nu = rng.random((H, H)); nu[:, 0] = nu[0, :] = 0
    a, x = np.indices((H, H)); nu[(a == x) | (abs(a-x) > .8*M)] = 0
    nu *= 0.1*(pi.min()*phi*m0)/nu.max()
    full = pi*(1 - nu/(phi*m0*pi)); op = nu.sum(1)/(phi*m0)
    k = phi*m0
    e = 0
    e = max(e, abs(full.sum()+op.sum()-pi.sum()))                         # total
    e = max(e, abs(full.sum(1)+op-pi.sum(1)).max())                       # parent keeps its law
    e = max(e, abs(k*(pi.sum(0)-full.sum(0))-nu.sum(0)).max())            # number of leaf falls by P's chance
    L = np.bincount(abs(a-x).ravel(), (pi-full).ravel(), M+1)*k
    D = np.bincount(abs(a-x).ravel(), nu.ravel(), M+1)
    e = max(e, abs(L-D).max(), D[int(.8*M)+1:].max())
    print(f"M={M} e0={e0}: each number has chance >= {low/4:.3f}/H (asked 1/4); identities off by {e:.1e}; factor in [{(1-nu/(k*pi)).min():.3f}, 1]")
    return low >= 1 and e < 1e-9

good = True
good &= part1(300, 6, [0], [1, 9, 299], [4])
good &= part1(300, 8, [0, 1, 2], [3, 20, 291, 300], [1, 2, 7])
good &= part1(401, 10, [0, 2], [5, 30, 380, 399], [2, 11])
for e0 in (5, 10, 15): good &= part2(200, 20, e0, 20, .5)
print("ALL HOLD" if good else "FAILURE")

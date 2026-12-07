// Shared leg solver: u at position gX, gap [gP, gP+gW-1]; k = gW/2 legs u-a-b with a,b in the gap,
// lengths |u-a| and |a-b| using exactly the set R (bitmask of lengths).  Exhaustive with pruning + memo.
int gX, gW, gP; std::set<std::pair<U,U>> memo;
inline int cellAt(int r) { int c = gX < gP ? gX + r : gX - r; return (c >= gP && c < gP + gW) ? c : -1; }
bool legsR(U H, U R) {
    if (!H) return true;
    int pairs = __builtin_popcountll(H) / 2, ff = 0, fs = 0;
    for (U t = R; t; t &= t-1) { int r = __builtin_ctzll(t); int c = cellAt(r);
        bool canF = c >= 0 && (H >> c & 1), canS = r < gW;
        if (!canF && !canS) return false; if (!canS) ff++; if (!canF) fs++; }
    if (ff > pairs || fs > pairs) return false;
    for (U t = H; t; t &= t-1) { int c = __builtin_ctzll(t); bool role = false;
        for (U s2 = H & ~(1ULL << c); s2 && !role; s2 &= s2-1) { int o = __builtin_ctzll(s2); int d = abs(o - c);
            if (!(R >> d & 1)) continue; int dc = abs(c - gX), dn = abs(o - gX);
            if ((R >> dc & 1) && dc != d) role = true; else if ((R >> dn & 1) && dn != d) role = true; }
        if (!role) return false; }
    std::pair<U,U> key(H, R); if (memo.count(key)) return false;
    int h = __builtin_ctzll(H); U rest = H & (H-1);
    for (U t = rest; t; t &= t-1) {
        int o = __builtin_ctzll(t); int d = o - h;
        if (!(R >> d & 1)) continue;
        int d1 = abs(h - gX);
        if (d1 != d && (R >> d1 & 1) && legsR(rest & ~(1ULL << o), R & ~(1ULL << d) & ~(1ULL << d1))) return true;
        d1 = abs(o - gX);
        if (d1 != d && (R >> d1 & 1) && legsR(rest & ~(1ULL << o), R & ~(1ULL << d) & ~(1ULL << d1))) return true;
    }
    memo.insert(key); return false;
}
bool solveLegs(int x, int p, int w, U R) { gX = x; gP = p; gW = w; memo.clear(); return legsR(((1ULL << w) - 1) << p, R); }

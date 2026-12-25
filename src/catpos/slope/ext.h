// Second kind of search: always make the smallest or the largest missing sum (whichever has fewer ways), over all edges at once.
// Same idea as check_aprime/tail_second.cpp. U = type of the sets of sums and places: u64 to 62 nodes, M (128 bits)
// to 120 nodes; init REFUSES longer words. The caller runs verify().
#pragma once
#include "core.h"
inline int lo_(u64 x) { return __builtin_ctzll(x); } inline int hi_(u64 x) { return 63 - __builtin_clzll(x); } inline int cnt_(u64 x) { return __builtin_popcountll(x); } inline u64 flip_(u64 x) { return rev64(x); }
inline int lo_(M x) { return ctz(x); } inline int hi_(M x) { return top(x); } inline int cnt_(M x) { return pop(x); } inline M flip_(M x) { return rv(x, 128); }
template <class U> struct ExtT { static const int B = 8 * sizeof(U), V = B == 64 ? 64 : 124; int L, n, S[2], ne, side[V], nb[V][3], deg[V], leafOf[V], ea[V], eb[V], pos[V]; U used, all, fr[2]; bool two[V]; int par; long nodes, limit; bool hit; u64 r = 88172645463325252ull; vector<uint16_t> buf[V + 6]; int depth;
  static U odd() { U o = 0; for (int i = 1; i < B; i += 2) o |= U(1) << i; return o; }
  u64 rnd() { r ^= r << 13; r ^= r >> 7; r ^= r << 17; return r; }
  void init(W w) { if (w.n() > V - 2) { puts("Ext: too long"); exit(1); } L = n = w.L; ne = 0; S[0] = S[1] = 0; fill(deg, deg + V, 0); fill(leafOf, leafOf + V, -1); auto add = [&](int a, int b) { nb[a][deg[a]++] = b; nb[b][deg[b]++] = a; if (side[a]) swap(a, b); ea[ne] = a; eb[ne++] = b; };
    for (int i = 0; i < L; i++) side[i] = i & 1; for (int i = 0; i < L; i++) { if (i) add(i - 1, i); if (w.at(i)) { side[n] = 1 - (i & 1); leafOf[i] = n; add(i, n); n++; } } for (int v = 0; v < n; v++) S[side[v]]++, two[v] = deg[v] == 2; all = (U(1) << (n - 1)) - 1; }
  bool put(int v, int p) { if (!(fr[side[v]] >> p & 1)) return false; U ad = 0; for (int k = 0; k < deg[v]; k++) if (pos[nb[v][k]] >= 0) ad |= U(1) << (p + pos[nb[v][k]]); if (ad & used) return false; used |= ad; pos[v] = p; fr[side[v]] ^= U(1) << p; if (two[v]) par ^= p & 1; return true; }
  void take(int v) { int p = pos[v]; pos[v] = -1; fr[side[v]] ^= U(1) << p; if (two[v]) par ^= p & 1; for (int k = 0; k < deg[v]; k++) if (pos[nb[v][k]] >= 0) used ^= U(1) << (p + pos[nb[v][k]]); }
  bool rec() { if (used == all) return true; if (++nodes > limit) { hit = true; return false; } U al[V], uni[2] = {0, 0}; int t2 = 0, wv = -1;
    for (int v = 0; v < n; v++) { if (pos[v] >= 0) { al[v] = U(1) << pos[v]; continue; } U bad = 0; for (int k = 0; k < deg[v]; k++) if (pos[nb[v][k]] >= 0) bad |= used >> pos[nb[v][k]]; al[v] = fr[side[v]] & ~bad; if (two[v]) t2++, wv = v; }
    if (!t2 && par) return false; if (t2 == 1) al[wv] &= par ? odd() : odd() >> 1; for (int v = 0; v < n; v++) if (pos[v] < 0) { if (!al[v]) return false; uni[side[v]] |= al[v]; } if ((fr[0] & ~uni[0]) | (fr[1] & ~uni[1])) return false;
    U miss = all & ~used, ml[V], mh[V]; int lo = lo_(miss), hi = hi_(miss), cl = 0, ch = 0;
    for (int e = 0; e < ne; e++) { int a = ea[e], b = eb[e]; if (pos[a] >= 0 && pos[b] >= 0) { ml[e] = mh[e] = 0; continue; } U x = flip_(al[b]); ml[e] = al[a] & (x >> (B - 1 - lo)); mh[e] = al[a] & (x >> (B - 1 - hi)); cl += cnt_(ml[e]); ch += cnt_(mh[e]); }
    if (!cl || !ch) return false; int s = lo, c = cl; U* m = ml; if (ch < cl || (ch == cl && (rnd() >> 20 & 1))) s = hi, c = ch, m = mh;
    auto& op = buf[++depth]; op.clear(); for (int e = 0; e < ne; e++) for (U x = m[e]; x; x &= x - 1) op.push_back(e << 7 | lo_(x));
    for (int i = 0; i < c; i++) { swap(op[i], op[i + (rnd() >> 16) % (c - i)]); int e = op[i] >> 7, p = op[i] & 127, a = ea[e], b = eb[e]; bool na = pos[a] < 0, nbb = pos[b] < 0; if (na && !put(a, p)) continue; if (nbb && !put(b, s - p)) { if (na) take(a); continue; } if (rec()) return true; if (nbb) take(b); if (na) take(a); if (hit) { depth--; return false; } }
    depth--; return false; }
  int run(int p, int q, long lim) { fill(pos, pos + n, -1); used = 0; fr[0] = (U(1) << S[0]) - 1; fr[1] = (U(1) << S[1]) - 1; par = (S[0] - 1) * (S[1] - 1) & 1; nodes = 0; limit = lim; hit = false; depth = 0; if (!put(0, p) || !put(L - 1, q)) return 0; if (rec()) return 1; return hit ? -1 : 0; }
  void get(Lab& a) const { a.s.resize(L); a.l.assign(L, -1); for (int i = 0; i < L; i++) { a.s[i] = pos[i]; if (leafOf[i] >= 0) a.l[i] = pos[leafOf[i]]; } } };
typedef ExtT<u64> Ext; typedef ExtT<M> ExtL;

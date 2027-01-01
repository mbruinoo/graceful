// zero.cpp N : Z(legs) = number of graceful labellings (copies counted) of the spider with these legs that put 0 on the centre (1 or 2 legs: a path seen from that node).
// Checks for all leg lists with at most N nodes: Z(legs + one more leg of length a) >= Z(legs), and prints every exception.
// and that joining two legs into one never raises Z.  Plain search over arcs, tallied by leg list.   Build: g++ -O2 -std=c++17 -o zero zero.cpp
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; typedef long long ll; int n, dg[32], en[32], sz[32]; map<V, ll> Z;   // en = other end of the piece (ends only), sz = nodes in it
map<V, ll> cur; V legs;
void rec(int d) {   // arcs at 0: joins the piece ending at y to 0; en = 0 then means "hangs at 0", sz = its length so far
    if (!d) { V l; for (int v = 1; v < n; v++) if (dg[v] == 1) { l.push_back(sz[v]); } sort(l.begin(), l.end()); cur[l]++; return; }
    for (int x = 0; x + d < n; x++) { int y = x + d; if (dg[y] == 2 || (x && dg[x] == 2)) continue;
        if (!x) { int o = en[y]; if (o == 0) continue; int so = sz[o], eo = en[o]; dg[y]++; en[o] = 0; rec(d - 1); dg[y]--; en[o] = eo; sz[o] = so; continue; }
        int a = en[x], b = en[y]; if (a == y || (a == 0 && b == 0)) continue; int sa = sz[x], sb = sz[y];
        dg[x]++; dg[y]++; int t = sa + sb; int ea = a ? en[a] : 0, eb = b ? en[b] : 0, za = a ? sz[a] : 0, zb = b ? sz[b] : 0;
        if (a && b) { en[a] = b; en[b] = a; sz[a] = sz[b] = t; } else if (a) { en[a] = 0; sz[a] = t; } else { en[b] = 0; sz[b] = t; }
        rec(d - 1); dg[x]--; dg[y]--; if (a) en[a] = ea, sz[a] = za; if (b) en[b] = eb, sz[b] = zb; en[x] = a; en[y] = b; sz[x] = sa; sz[y] = sb; }
}
int main(int, char** v) {
    int N = atoi(v[1]); Z[{}] = 1;
    for (n = 2; n <= N; n++) { for (int i = 0; i < n; i++) en[i] = i, sz[i] = 1, dg[i] = 0; cur.clear(); rec(n - 1);
        for (auto& [l, c] : cur) { ll a = 1; map<int, int> m; for (int x : l) a *= ++m[x]; Z[l] = c * a; }
        ll mt = 0, mb = 0, me = 0, tot = 0, bad = 0, zero = 0; double low = 1e9, jl = 1e9; V lw, jw; function<void(int, int, V&)> go = [&](int left, int mx, V& l) { if (!left) { V s(l.rbegin(), l.rend()); ll z = Z.count(s) ? Z[s] : 0; if (!z) { zero++; printf("  Z = 0: legs"); for (int q : s) printf(" %d", q); puts(""); }
                for (size_t i = 0; i < s.size(); i++) for (size_t j = i + 1; j < s.size(); j++) { V r; for (size_t k = 0; k < s.size(); k++) if (k != i && k != j) r.push_back(s[k]); r.push_back(s[i] + s[j]); sort(r.begin(), r.end()); ll y = Z.count(r) ? Z[r] : 0; mt++; if (y > z) { mb++; printf("  Z rises %lld -> %lld on joining legs %d and %d of", z, y, s[i], s[j]); for (int q : s) printf(" %d", q); puts(""); } if (y == z) me++; if (s.size() > 2 && (double)z / y < jl) jl = (double)z / y, jw = s; }
                for (size_t i = 0; i < s.size(); i++) { if (i && s[i] == s[i - 1]) continue; V r = s; r.erase(r.begin() + i); ll y = Z.count(r) ? Z[r] : 0; tot++; if (y && r.size() > 1 && (double)z / y < low) low = (double)z / y, lw = s; if (z < y) { bad++; printf("  Z falls %lld -> %lld on adding leg %d to legs", y, z, s[i]); for (int q : r) printf(" %d", q); puts(""); } } return; }
            for (int x = min(mx, left); x; x--) { l.push_back(x); go(left - x, x, l); l.pop_back(); } }; V l; go(n - 1, n - 1, l);
        printf("n=%d joinings %lld, rises %lld, equal %lld; leg additions %lld, falls %lld, spiders with Z=0: %lld; smallest ratio (2+ legs before) %.3f at", n, mt, mb, me, tot, bad, zero, low); for (int q : lw) printf(" %d", q); printf("; smallest Z ratio over joinings %.3f at", jl); for (int q : jw) printf(" %d", q); puts(""); fflush(stdout); }
}

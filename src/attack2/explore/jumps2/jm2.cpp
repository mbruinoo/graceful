// jm.cpp -- exact decider for jump multisets.
// A multiset X of D integers is a jump multiset (JM) if X = {rho(x)-x : x in [1,D]}
// for a permutation rho of [1,D].
//
// Method: scan positions p = 1..D left to right.  Each position has one in-arc and
// one out-arc.  An up-arc (positive jump) is created at its source and is pending
// until its target; a down-arc (negative jump) is created at its target and is
// pending until its source.  State = (p, pending up-targets, pending down-sources,
// remaining counts); failed states are memoised.
//
// Input : lines "D x1 x2 ... xD"     Output: "YES r1 r2 ... rD" (rho(1..D)) or "NO".
// Every YES is re-checked (jumps sorted and compared) before printing.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;

int D, V;                 // values in [-V, V]
vector<int> cnt;          // cnt[v+V]
vector<int> rho;
unordered_set<string> failed;
int FL = getenv("FORCE_LAST") ? atoi(getenv("FORCE_LAST")) : 0; // rho(D) = D - FL
int FI = getenv("FORCE_IN") ? atoi(getenv("FORCE_IN")) : 0; // rho^{-1}(D) = D - FI
bool ORD = getenv("ORD") != nullptr; bool ORDU = ORD || getenv("ORDU"); bool ORDD = ORD || getenv("ORDD"); // order-preserving up and down matchings (polyomino mode)

string key(int p, ull U, ull W) {
    string s;
    s.reserve(24 + cnt.size());
    s.append((char*)&p, sizeof p);
    s.append((char*)&U, sizeof U);
    s.append((char*)&W, sizeof W);
    for (int c : cnt) s.push_back((char)c);
    return s;
}

// U: bit i set => position p+i is the target of a pending up-arc
// W: bit i set => position p+i is the source of a pending down-arc
// upsrc[i], dnsrc: we also need to know who points where to build rho.
// We store: for pending up-arc with target t: source in upFrom[t].
//           for pending down-arc with source s: its target in dnTo[s].
vector<int> upFrom, dnTo;

bool go(int p, ull U, ull W) {
    if (p > D) return U == 0 && W == 0;
    // pending arcs must land inside [1,D]: guaranteed by creation
    string k = key(p, U, W);
    if (failed.count(k)) return false;
    int a = U & 1, b = W & 1;
    ull U1 = U >> 1, W1 = W >> 1;
    auto tryUp = [&](ull Wn, auto &&cont) -> bool {
        // create up-arc from p with length u
        for (int u = 1; u <= V && p + u <= D; u++) {
            if (!cnt[u + V]) continue;
            if (U >> u & 1) continue;
            if (ORDU && (U >> u)) continue;
            if (FI && p + u == D && u != FI) continue;
            cnt[u + V]--;
            rho[p] = p + u;
            upFrom[p + u] = p;
            bool ok = cont(U | (1ULL << u));
            cnt[u + V]++;
            if (ok) return true;
        }
        return false;
    };
    bool ok = false;
    if (a && b) {
        // in = up-arc landing, out = pending down-arc
        rho[upFrom[p]] = p;
        rho[p] = dnTo[p];
        ok = go(p + 1, U1, W1);
    } else if (a && !b) {
        rho[upFrom[p]] = p;
        ok = tryUp(W, [&](ull Un) { return go(p + 1, Un >> 1, W1); });
    } else {
        // in-arc must be a new down-arc (or a fixed point if also !b)
        if (!b && cnt[V]) {
            cnt[V]--;
            rho[p] = p;
            ok = go(p + 1, U1, W1);
            cnt[V]++;
        }
        for (int d = 1; !ok && d <= V && p + d <= D; d++) {
            if (!cnt[V - d]) continue;
            if (W >> d & 1) continue;
            if (FL && p + d == D && d != FL) continue;
            if (ORDD && (W >> d)) continue;
            cnt[V - d]--;
            dnTo[p + d] = p;
            ull Wn = W | (1ULL << d);
            if (b) {
                rho[p] = dnTo[p];
                ok = go(p + 1, U1, Wn >> 1);
            } else {
                ok = tryUp(Wn, [&](ull Un) { return go(p + 1, Un >> 1, Wn >> 1); });
            }
            cnt[V - d]++;
        }
    }
    if (!ok) failed.insert(k);
    return ok;
}

int main() {
    string line;
    while (getline(cin, line)) {
        istringstream is(line);
        if (!(is >> D)) continue;
        vector<int> X(D);
        long long s = 0;
        V = 0;
        for (auto &x : X) { is >> x; s += x; V = max(V, abs(x)); }
        if (s != 0 || V >= D && D > 0 && V > 0) { // |jump| <= D-1
            if (s != 0 || V > D - 1) { puts("NO"); continue; }
        }
        if (D > 62) { puts("SKIP"); continue; }
        cnt.assign(2 * V + 1, 0);
        for (int x : X) cnt[x + V]++;
        rho.assign(D + 2, 0); upFrom.assign(D + 70, 0); dnTo.assign(D + 70, 0);
        failed.clear();
        bool ok = go(1, 0, 0);
        if (!ok) { puts("NO"); fflush(stdout); continue; }
        // verify
        vector<int> J, seen(D + 1, 0);
        bool good = true;
        for (int x = 1; x <= D; x++) {
            if (rho[x] < 1 || rho[x] > D || seen[rho[x]]++) good = false;
            else J.push_back(rho[x] - x);
        }
        vector<int> Xs = X; sort(Xs.begin(), Xs.end()); sort(J.begin(), J.end());
        if (!good || J != Xs) { puts("BUG"); fflush(stdout); continue; }
        printf("YES");
        for (int x = 1; x <= D; x++) printf(" %d", rho[x]);
        puts("");
        fflush(stdout);
    }
}

// B5: the cancellation question on big random trees. For a uniform random tree T on N dots and a random leaf l:
// find a graceful line of T - l by annealing (swap moves), put l on the new top slot (defect 1 unless the parent is
// at slot 0), then (a) exact distance 1 or 2 by swap / one-dot-shift moves, (b) if farther, a walk that never rises
// above defect CAP (swap moves, random, accept equal or lower, occasionally higher within the cap) until graceful.
// usage: ./bigrepair N TREES SEED CAP STEPS
#include <bits/stdc++.h>
using namespace std;
int N; vector<vector<int>> adj; vector<pair<int,int>> E; mt19937_64 rng;
struct St { vector<int> pos, at; vector<int> cnt; int miss; };
static void init(St& s, const vector<int>& pos) { s.pos = pos; s.at.assign(N, -1); for (int v = 0; v < N; v++) s.at[pos[v]] = v; s.cnt.assign(N, 0);
  for (auto& e : E) s.cnt[abs(pos[e.first] - pos[e.second])]++; s.miss = 0; for (int d = 1; d < N; d++) if (!s.cnt[d]) s.miss++; }
static inline void dec(St& s, int d) { if (--s.cnt[d] == 0) s.miss++; }
static inline void inc(St& s, int d) { if (s.cnt[d]++ == 0) s.miss--; }
static void swapDots(St& s, int a, int b) {            // a, b vertices
  for (int w : adj[a]) if (w != b) dec(s, abs(s.pos[a] - s.pos[w])); for (int w : adj[b]) if (w != a) dec(s, abs(s.pos[b] - s.pos[w]));
  swap(s.pos[a], s.pos[b]); s.at[s.pos[a]] = a; s.at[s.pos[b]] = b;
  for (int w : adj[a]) if (w != b) inc(s, abs(s.pos[a] - s.pos[w])); for (int w : adj[b]) if (w != a) inc(s, abs(s.pos[b] - s.pos[w])); }
static int defectOfPos(const vector<int>& pos) { vector<int> c(N, 0); for (auto& e : E) c[abs(pos[e.first] - pos[e.second])]++; int m = 0; for (int d = 1; d < N; d++) if (!c[d]) m++; return m; }
// anneal to a graceful line of the tree on vertices with mask (excluded vertex ex = -1 for none) -- used on T - l
static bool anneal(int n, const vector<vector<int>>& A, const vector<pair<int,int>>& EE, vector<int>& out, long maxSteps) {
  // local copies with globals swapped
  int saveN = N; auto saveAdj = adj; auto saveE = E; N = n; adj = A; E = EE;
  vector<int> pos(N); iota(pos.begin(), pos.end(), 0); shuffle(pos.begin(), pos.end(), rng); St s; init(s, pos);
  double T0 = 0.6; bool ok = false;
  for (long it = 0; it < maxSteps; it++) {
    if (s.miss == 0) { ok = true; break; }
    int a = rng() % N, b = rng() % N; if (a == b) continue; int before = s.miss; swapDots(s, a, b);
    int dlt = s.miss - before; double T = T0 * (1.0 - (double)(it % 2000000) / 2000000) + 0.05;
    if (dlt > 0 && (double)(rng() % 1000000) / 1e6 >= exp(-dlt / T)) swapDots(s, a, b);
  }
  out = s.pos; N = saveN; adj = saveAdj; E = saveE; return ok;
}
int main(int argc, char** argv) {
  int NN = atoi(argv[1]), TR = atoi(argv[2]); rng.seed(atoll(argv[3])); int CAP = atoi(argv[4]); long STEPS = atol(argv[5]);
  map<string, int> tally; vector<long> walkMoves; vector<int> movedDots;
  for (int t = 0; t < TR; t++) {
    // random labelled tree by Pruefer
    int n = NN; vector<int> pr(n - 2); for (auto& x : pr) x = rng() % n; vector<int> deg(n, 1); for (int x : pr) deg[x]++;
    priority_queue<int, vector<int>, greater<int>> lv; for (int i = 0; i < n; i++) if (deg[i] == 1) lv.push(i);
    vector<pair<int,int>> ET; for (int x : pr) { int l = lv.top(); lv.pop(); ET.push_back({l, x}); if (--deg[x] == 1) lv.push(x); }
    { int a = lv.top(); lv.pop(); int b = lv.top(); ET.push_back({a, b}); }
    vector<vector<int>> AT(n); for (auto& e : ET) { AT[e.first].push_back(e.second); AT[e.second].push_back(e.first); }
    vector<int> leaves; for (int v = 0; v < n; v++) if (AT[v].size() == 1) leaves.push_back(v);
    int l = leaves[rng() % leaves.size()], par = AT[l][0];
    // T - l on vertices 0..n-2 (relabel l -> last)
    vector<int> id(n), rid; for (int v = 0, k = 0; v < n; v++) if (v != l) { id[v] = k++; rid.push_back(v); }
    vector<pair<int,int>> EP; for (auto& e : ET) if (e.first != l && e.second != l) EP.push_back({id[e.first], id[e.second]});
    vector<vector<int>> AP(n - 1); for (auto& e : EP) { AP[e.first].push_back(e.second); AP[e.second].push_back(e.first); }
    vector<int> gp; if (!anneal(n - 1, AP, EP, gp, 40000000)) { tally["no graceful line of T-l found (cap)"]++; continue; }
    // canonical line of T: T-l line plus l on slot n-1
    N = n; adj = AT; E = ET; vector<int> pos(n); for (int k = 0; k < n - 1; k++) pos[rid[k]] = gp[k]; pos[l] = n - 1;
    St s; init(s, pos);
    if (s.miss == 0) { tally["parent at slot 0: graceful at once"]++; continue; }
    // (a) distance 1 / 2 by swaps and shifts (shift: move one dot to another slot)
    auto moves = [&](const vector<int>& p, vector<vector<int>>& out) {
      out.clear(); vector<int> at(N); for (int v = 0; v < N; v++) at[p[v]] = v;
      for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) { vector<int> q = p; swap(q[at[i]], q[at[j]]); out.push_back(q); }
      for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) { if (abs(i - j) < 2) continue; vector<int> q = p;
        for (int v = 0; v < N; v++) { int k = p[v]; if (k == i) q[v] = j; else if (i < j && k > i && k <= j) q[v] = k - 1; else if (j < i && k >= j && k < i) q[v] = k + 1; } out.push_back(q); } };
    vector<vector<int>> nb; moves(pos, nb); int dist = 0;
    for (auto& q : nb) if (defectOfPos(q) == 0) { dist = 1; break; }
    if (!dist) { vector<vector<int>> nb2; for (auto& q : nb) { if (defectOfPos(q) > 2) continue; moves(q, nb2); for (auto& r : nb2) if (defectOfPos(r) == 0) { dist = 2; break; } if (dist) break; } }
    if (dist) { tally["exact distance " + to_string(dist)]++; continue; }
    // (b) capped walk
    long it, acc = 0; bool ok = false;
    for (it = 0; it < STEPS; it++) { if (s.miss == 0) { ok = true; break; }
      int a = rng() % N, b = rng() % N; if (a == b) continue; int before = s.miss; swapDots(s, a, b);
      if (s.miss > CAP || (s.miss > before && rng() % 10 != 0)) swapDots(s, a, b); else acc++; }
    if (ok) { tally["distance > 2; capped walk succeeded"]++; walkMoves.push_back(acc); int mv = 0; for (int v = 0; v < N; v++) mv += s.pos[v] != pos[v]; movedDots.push_back(mv); } else tally["distance > 2; capped walk failed (step cap)"]++;
  }
  printf("N=%d trees=%d cap=%d steps=%ld\n", NN, TR, CAP, STEPS);
  for (auto& kv : tally) printf("  %s: %d\n", kv.first.c_str(), kv.second);
  if (!walkMoves.empty()) { sort(walkMoves.begin(), walkMoves.end()); printf("  accepted swaps in successful walks (median, max): %ld, %ld\n", walkMoves[walkMoves.size() / 2], walkMoves.back());
    sort(movedDots.begin(), movedDots.end()); printf("  dots on a different slot at the end (min, median, max): %d, %d, %d of %d\n", movedDots[0], movedDots[movedDots.size() / 2], movedDots.back(), NN); }
}

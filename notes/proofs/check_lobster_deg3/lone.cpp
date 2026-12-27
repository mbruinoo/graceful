// The two exceptions of Statement D, by a complete search of its own kind (section 6 of the proof).
// In 3131313 and 313101313 every node of the smaller side B has three edges, so B carries all edges, and the places of the big side A obey one equation.
// First the A-places of the inner spine nodes (they satisfy the equation), then the places of B one by one, then the leaves: each free A-place gets one edge.
#include <cstdio>
#include <cstring>
#include <cstdlib>
#include <vector>
using namespace std;
struct S { const char *w; int A, B, L; vector<int> top; int sp[9], b[9], c[9]; bool ua[17]; bool ub[8]; int cap[8]; unsigned long used; long nodes = 0; bool found = false; int nbl;
  bool take(int s) { if (s < 0 || s > A + B - 2 || (used >> s & 1)) return false; used |= 1ul << s; return true; }
  void leaves() { nodes++; int s = 0; int N = A + B - 1; while (s < N && (used >> s & 1)) s++; if (s == N) { found = true; return; } for (int y = 0; y < B && !found; y++) { int x = s - y; if (x < 0 || x >= A || ua[x] || !cap[y]) continue; ua[x] = true; cap[y]--; used |= 1ul << s; leaves(); used &= ~(1ul << s); cap[y]++; ua[x] = false; } }
  // B-nodes in the order of the word: spine letter 1 at k (one leaf, joined to k-1, k+1) and the node carried by a 3 at k (two leaves, joined to k)
  void bn(int k) { if (found) return; nodes++; if (k == L) { leaves(); return; } if (w[k] == '0') { bn(k + 1); return; } for (int y = 0; y < B; y++) if (!ub[y]) { unsigned long u = used; bool ok = w[k] == '3' ? take(sp[k] + y) : take(sp[k-1] + y) && take(sp[k+1] + y); if (ok) { ub[y] = true; cap[y] = w[k] == '3' ? 2 : 1; bn(k + 1); ub[y] = false; cap[y] = 0; } used = u; if (found) return; } }
  void an(int k, int sum, int want) { if (found) return; if (k == L - 1) { if (sum == want) bn(0); return; } if (w[k] == '1') { an(k + 1, sum, want); return; } int d = w[k] == '3' ? 2 : 1; for (int x = 0; x < A; x++) if (!ua[x] && sum + d * x <= want) { ua[x] = true; sp[k] = x; an(k + 1, sum + d * x, want); ua[x] = false; } }
  bool run(int p, int q) { memset(ua, 0, sizeof ua); memset(ub, 0, sizeof ub); memset(cap, 0, sizeof cap); used = 0; found = false; nodes = 0; sp[0] = p; sp[L-1] = q; ua[p] = ua[q] = true; int n = A + B; an(1, p + q, (n - 1) * (n - 2) / 2 - 3 * B * (B - 1) / 2 - A * (A - 1) / 2); return found; } };
int main() { S t[2] = {{"3131313", 15, 7, 7, {}, {}, {}, {}, {}, {}, {}, 0}, {"313101313", 17, 8, 9, {}, {}, {}, {}, {}, {}, {}, 0}}; int bad = 0;
  for (auto &s : t) { printf("%s, both ends on the side of %d nodes; pairs p < q, p <= 4, not (0, <= 4):\n", s.w, s.A); long tot = 0, odd = 0; for (int p = 0; p <= 4; p++) for (int q = p + 1; q < s.A; q++) { if (!p && q < 5) continue; int n = s.A + s.B; if (((s.A - 1) * (s.B - 1) - p - q) & 1 && s.w[4] == '3') { odd++; continue; } bool r = s.run(p, q); tot++; if (!r) printf("   (%d,%d) IMPOSSIBLE, %ld nodes of the search\n", p, q, s.nodes), bad++; (void)n; } printf("   %ld pairs searched, %ld excluded by the count mod 2, all others possible\n", tot, odd); }
  return bad != 3; }

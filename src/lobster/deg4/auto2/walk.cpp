// The walk of ../auto/auto.cpp (same trie, joins, parity walk and dominance rule, from ../resets/table.h) with less memory:
// states are followed smallest set first, not level by level; sets sit in one array; a word is rebuilt from parent links.
//   ./walk ALPHABET rows...   env REF=file (refused words), CAP=states (stop), MAXREF=n (stop), CERT=file (write kept sets)
#include "../resets/table.h"
#include <chrono>
static const int WT[15] = {3,4,5,6,5,6,7,7,8,9,3,4,5,2,1};
static const int G = 100, T0 = 101, T1 = 102;
static int par(int k, int l) { if (!k) return 0; k--; int s = k & 1, m = k >> 1 & 3, h = k >> 3; if (s == 0) { if (l == 14) m += 1; else if (l == 0) m += 3, h += 2; else return 0; } else { if (l == 10) m += 3, h += 2; else if (l == 12) m += 5, h += 4; else return 0; } return 1 + (1 - s) + 2 * (m & 3) + 8 * (h & 3); }
static bool closes(int c, int l) { int s = (c - 1) & 1, m = (c - 1) >> 1 & 3, h = (c - 1) >> 3; if (s) { if (l == 14) m += 1, h += 1; else if (l == 4) m += 5, h += 3; else if (l == 6) m += 7, h += 5; else if (l == 9) m += 9, h += 7; else return false; } else { if (l == 13) m += 2, h += 1; else return false; } return (m * (m - 1) / 2 + h * (h - 1) / 2) & 1; }
static int nxt(int c, int l) { if (c == G || c == T0 || c == T1) return (c == T0 && l == 14) ? T1 : (c == T1 && l == 14) ? T1 : G; int k = par(c, l); if (k) return k; return closes(c, l) ? T0 : G; }
struct K { size_t off; unsigned len, parent; unsigned char c, n, l; };
static vector<int> A; static vector<K> all; static vector<vector<unsigned>> at; static vector<unsigned> empties;
static bool covered(const int *s, int len, int c, int n, vector<int> &mark, int &stamp) {
  ++stamp; for (int i = 0; i < len; i++) mark[s[i]] = stamp;
  auto test = [&](unsigned i) { const K &k = all[i]; if (k.n < n || (k.c != c && k.c != G) || (int)k.len > len) return false; for (unsigned j = 0; j < k.len; j++) if (mark[A[k.off + j]] != stamp) return false; return true; };
  for (unsigned i : empties) if (test(i)) return true;
  for (int j = 0; j < len; j++) for (unsigned i : at[s[j]]) if (test(i)) return true;
  return false; }
static string word(unsigned i) { string w; while (i) { w += LT[all[i].l]; i = all[i].parent; } reverse(w.begin(), w.end()); return w; }
int main(int argc, char **v) {
  string al = v[1]; vector<string> files(v + 2, v + argc);
  auto t0 = chrono::steady_clock::now(); auto sec = [&] { return (long)chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now() - t0).count(); };
  long nr = load(files); fprintf(stderr, "rows %ld, trie %zu, %lds\n", nr, T.size(), sec());
  size_t cap = getenv("CAP") ? atol(getenv("CAP")) : 30000000; long maxref = getenv("MAXREF") ? atol(getenv("MAXREF")) : 1L << 60;
  FILE *ref = getenv("REF") ? fopen(getenv("REF"), "w") : 0; vector<int> letters; for (char ch : al) letters.push_back(val(ch));
  at.resize(T.size()); vector<vector<unsigned>> Q(4096); size_t low = 0;
  auto keep = [&](const int *s, int len, int c, int n, unsigned parent, int l) { unsigned i = all.size(); all.push_back({A.size(), (unsigned)len, parent, (unsigned char)c, (unsigned char)n, (unsigned char)l}); A.insert(A.end(), s, s + len);
    int best = -1; size_t bs = ~0ull; for (int j = 0; j < len; j++) if (at[s[j]].size() < bs) bs = at[s[j]].size(), best = s[j]; if (best < 0) empties.push_back(i); else at[best].push_back(i);
    size_t b = min(len, 4095); Q[b].push_back(i); low = min(low, b); };
  S z{root[16], root[0]}; sort(z.begin(), z.end()); keep(z.data(), z.size(), 9, 1, 0, 0);
  const int NT = 4, BATCH = 4096; long nref = 0, done = 0, last = 0;
  struct C { S s; unsigned parent; unsigned char c, n, l, refd; };
  vector<vector<int>> mark(NT + 1, vector<int>(T.size(), 0)); vector<int> stamp(NT + 1, 0);
  while (all.size() < cap && nref < maxref) {
    vector<unsigned> batch; while (batch.size() < BATCH) { while (low < Q.size() && Q[low].empty()) low++; if (low == Q.size()) break; batch.push_back(Q[low].back()); Q[low].pop_back(); }
    if (batch.empty()) break;
    vector<vector<C>> out(NT); atomic<size_t> it{0}; vector<thread> th;
    for (int t = 0; t < NT; t++) th.emplace_back([&, t] { size_t j; S s, o; while ((j = it++) < batch.size()) { unsigned i = batch[j]; const K x = all[i]; s.assign(A.begin() + x.off, A.begin() + x.off + x.len);
          for (int l : letters) { int m = step(s, l, o), c = nxt(x.c, l); bool refd = l == 14 && !m && c != T0 && x.n + 1 > 27; int n = min(28, x.n + WT[l]), cc = c == T1 ? G : c;
            bool cov = covered(o.data(), o.size(), cc, n, mark[t], stamp[t]); if (refd || !cov) out[t].push_back({cov ? S() : o, i, (unsigned char)cc, (unsigned char)n, (unsigned char)l, (unsigned char)((refd ? 1 : 0) | (cov ? 2 : 0))}); } } });
    for (auto &x : th) x.join(); done += batch.size();
    vector<C *> cand; for (auto &p : out) for (auto &k : p) { if (k.refd & 1) { nref++; if (ref) fprintf(ref, "%s%c\n", word(k.parent).c_str(), LT[k.l]); } if (!(k.refd & 2)) cand.push_back(&k); }
    sort(cand.begin(), cand.end(), [](C *a, C *b) { if (a->s.size() != b->s.size()) return a->s.size() < b->s.size(); if (a->n != b->n) return a->n > b->n; if (a->parent != b->parent) return a->parent < b->parent; return a->l < b->l; });
    for (C *k : cand) if (!covered(k->s.data(), k->s.size(), k->c, k->n, mark[NT], stamp[NT])) keep(k->s.data(), k->s.size(), k->c, k->n, k->parent, k->l);
    if (sec() - last >= 30) { last = sec(); size_t q = 0; for (auto &b : Q) q += b.size(); fprintf(stderr, "followed %ld, kept %zu, waiting %zu, size %zu, refused %ld, %lds\n", done, all.size(), q, low, nref, sec()); if (ref) fflush(ref); }
  }
  bool closed = true; for (auto &b : Q) closed &= b.empty();
  printf("alphabet %s: %s, followed %ld, states kept %zu, refused %ld, %lds\n", al.c_str(), closed ? "CLOSED" : "open", done, all.size(), nref, sec()); if (ref) fclose(ref); }

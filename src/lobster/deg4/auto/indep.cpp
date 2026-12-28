// The second program: does every word over ALPHABET get a chain of rows?  It shares no code with auto.cpp or table.h and reads
// the rows alone (they are tested from the definition by ../check_rows.py).     ./indep ALPHABET rows...
//
// What it may use, and why (DEG4.md §1):
//   start   the first end leaf alone ends on place 0; a row "T S w q" says the start (that leaf, then w) can end on place q;
//   ring    if u can end on place p and there is a row "B p s q", then u s can end on q;  a row read backwards is "B q s' p";
//   shared  letter l has two branches, one-branch letters x and y.  If u x can end on place 0 and there is a row "B 0 y s q",
//           then u l s can end on q.  (The block's first node is the last node of u x.)
// A word is w ending in e (the far end leaf).  It is excused with at most 27 nodes (the Observation of DEG4.md: all such trees
// are settled) or with the parity property (DEG4.md §2: spine x y x y ... x, x in {e,0}, y in {a,c}, the number of y odd).
//
// Method: all words letter by letter.  What can still happen after u depends only on: the set of rows part-way through, the
// parity kind of u, and its number of nodes (up to 28).  A state is not followed if one already followed has a subset of its rows,
// no fewer nodes and the same parity kind (or none): every ending that the smaller one finishes, the larger one finishes too.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <string>
#include <unordered_map>
#include <vector>
using std::string; using std::vector;

static const char *NAMES = "0123456789abcde";
static int idx(char c) { return (int)(strchr(NAMES, c) - NAMES); }
static const int NODES[15] = {3, 4, 5, 6, 5, 6, 7, 7, 8, 9, 3, 4, 5, 2, 1};          // nodes a letter adds, its spine node included
// two-branch letters 0..9: the two one-branch letters (d a b c = a branch with 0 1 2 3 leaves)
static const char *SPLIT[10] = {"dd", "da", "db", "dc", "aa", "ab", "ac", "bb", "bc", "cc"};

struct Node { int next[15]; uint32_t exits; };
static vector<Node> g; static int entry[17];                                          // entry[16]: after the first end leaf (T rows)
static int fresh() { Node n; std::fill(n.next, n.next + 15, -1); n.exits = 0; g.push_back(n); return (int)g.size() - 1; }
static void insert(int at, const string &w, int q) { for (char c : w) { int l = idx(c); if (g[at].next[l] < 0) { int f = fresh(); g[at].next[l] = f; } at = g[at].next[l]; } g[at].exits |= 1u << (q > 30 ? 30 : q); }
static void merge_equal() {                                                           // children have larger numbers than parents
    vector<int> name(g.size()); std::map<vector<int>, int> seen; vector<Node> out;
    for (int i = (int)g.size() - 1; i >= 0; --i) { vector<int> key; for (int l = 0; l < 15; l++) key.push_back(g[i].next[l] < 0 ? -1 : name[g[i].next[l]]); key.push_back((int)g[i].exits);
        auto it = seen.find(key); if (it == seen.end()) { Node n; for (int l = 0; l < 15; l++) n.next[l] = key[l]; n.exits = g[i].exits; it = seen.emplace(key, (int)out.size()).first; out.push_back(n); } name[i] = it->second; }
    g.swap(out); for (int p = 0; p < 17; p++) entry[p] = name[entry[p]];
}

typedef vector<int> Set;
static unsigned advance(const Set &s, int l, Set &t) {                                // read one letter; returns the places the word can end on
    t.clear(); unsigned places = 0;
    for (int v : s) { int w = g[v].next[l]; if (w >= 0) { t.push_back(w); places |= g[w].exits; } }
    if (l < 10) for (int side = 0; side < 2; side++) {
        int x = idx(SPLIT[l][side]), y = idx(SPLIT[l][1 - side]); bool zero = false;
        for (int v : s) { int w = g[v].next[x]; if (w >= 0 && (g[w].exits & 1)) zero = true; }
        if (zero) { int w = g[entry[0]].next[y]; if (w >= 0) { t.push_back(w); places |= g[w].exits; } }
    }
    for (int p = 0; p < 16; p++) if (places >> p & 1) t.push_back(entry[p]);
    std::sort(t.begin(), t.end()); t.erase(std::unique(t.begin(), t.end()), t.end()); return places;
}
// parity kind of u: -1 = none; else (last letter was y?, number of y mod 2)
static int kind_next(int k, int l) { if (k < 0) return -1; bool wantY = k & 1; int t = k >> 1; if (!wantY) return (l == idx('e') || l == idx('0')) ? (t << 1 | 1) : -1; return (l == idx('a') || l == idx('c')) ? ((t ^ 1) << 1) : -1; }

struct State { Set rows; int kind, nodes; };
int main(int argc, char **argv) {
    vector<int> alpha; for (const char *c = argv[1]; *c; c++) alpha.push_back(idx(*c));
    for (int p = 0; p < 17; p++) entry[p] = fresh();
    long count = 0;
    for (int f = 2; f < argc; f++) { FILE *in = fopen(argv[f], "r"); if (!in) { perror(argv[f]); return 1; } char *line = nullptr; size_t cap = 0;
        while (getline(&line, &cap, in) > 0) { char kind[4], from[8], word[128]; int q, ok; if (sscanf(line, "%3s %7s %127s %d %d", kind, from, word, &q, &ok) != 5 || ok != 1) continue; count++;
            if (kind[0] == 'T') { insert(entry[16], word, q); continue; }
            int p = atoi(from); if (p < 16) insert(entry[p], word, q);
            if (q < 16) { string back(word); std::reverse(back.begin(), back.end()); insert(entry[q], back, p); } }
        fclose(in); free(line); }
    merge_equal(); fprintf(stderr, "rows %ld, nodes %zu\n", count, g.size());

    vector<State> kept; std::unordered_map<int, vector<int>> filed; vector<int> none; vector<int> mark(g.size(), -1); int tick = 0;
    auto dominated = [&](const State &s) { tick++; for (int v : s.rows) mark[v] = tick;
        auto test = [&](int i) { const State &k = kept[i]; if (k.nodes < s.nodes || (k.kind != s.kind && k.kind != -1) || k.rows.size() > s.rows.size()) return false; for (int v : k.rows) if (mark[v] != tick) return false; return true; };
        for (int i : none) if (test(i)) return true;
        for (int v : s.rows) { auto it = filed.find(v); if (it != filed.end()) for (int i : it->second) if (test(i)) return true; } return false; };
    auto keep = [&](const State &s) { int i = (int)kept.size(); kept.push_back(s); int best = -1; size_t size = SIZE_MAX; for (int v : s.rows) { size_t z = filed.count(v) ? filed[v].size() : 0; if (z < size) size = z, best = v; } if (best < 0) none.push_back(i); else filed[best].push_back(i); };

    State first; first.rows = {entry[0], entry[16]}; std::sort(first.rows.begin(), first.rows.end()); first.rows.erase(std::unique(first.rows.begin(), first.rows.end()), first.rows.end()); first.kind = 0; first.nodes = 1; keep(first);
    long refused = 0;
    for (size_t head = 0; head < kept.size(); head++) {                               // breadth first: kept is also the queue
        for (int l : alpha) { State t; Set rows = kept[head].rows; unsigned places = advance(rows, l, t.rows); int k = kept[head].kind, n = kept[head].nodes + NODES[l];
            // the far end leaf as the last letter: the word is whole now
            if (l == idx('e') && !places) { bool parity = k >= 0 && (k & 1) && ((k >> 1) & 1);                  // x was last before the far leaf, odd number of y
                if (!parity && n > 27) refused++; }
            t.kind = kind_next(k, l); t.nodes = n > 28 ? 28 : n; if (!dominated(t)) keep(t); }
        if ((head & 0xfffff) == 0 && head) fprintf(stderr, "followed %zu of %zu, refused %ld\n", head, kept.size(), refused);
    }
    printf("alphabet %s: states %zu, refused %ld\n", argv[1], kept.size(), refused); return refused != 0;
}

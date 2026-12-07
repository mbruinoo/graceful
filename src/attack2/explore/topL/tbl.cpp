// Exhaustive search for top blocks with arbitrary leg lengths.
// A top block at offset m: legs, leg i has length l_i >= 1; labels are exactly m+1..m+N,
// lengths (numbers) are exactly m+1..m+N, lengths strictly decrease outward, first label = first length.
// We deal the numbers from the top (m+N down to m+1); each number is given to one leg as its next move,
// up or down.  Legs of equal length that have not started are interchangeable (only the first is tried).
//
// Usage: tbl m l1 l2 ... [-c]       (-c: count all blocks, else stop at first and print it)
//        tbl m -eq L k [-c]          (k legs of length L)
// Output: SAT + block, or UNSAT, or COUNT n.  Every printed block is re-checked from the definition.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int m, N, K;
vector<int> len;           // leg lengths
vector<int> pos, tip;      // moves made, current tip label
vector<vector<int>> legl;  // labels per leg
vector<char> used;         // label used, index label-(m+1)
bool countMode = false, printAll = false;
ll cnt = 0, nodes = 0;
bool found = false;

bool check() {
    vector<int> L, X;
    for (int i = 0; i < K; i++) {
        int prev = 0, pl = INT_MAX;
        if ((int)legl[i].size() != len[i]) return false;
        for (int j = 0; j < len[i]; j++) {
            int x = legl[i][j];
            int d = abs(x - prev);
            if (d >= pl) return false;
            if (j == 0 && x != d) return false;
            L.push_back(d); X.push_back(x);
            pl = d; prev = x;
        }
    }
    sort(L.begin(), L.end()); sort(X.begin(), X.end());
    for (int i = 0; i < N; i++) if (L[i] != m + 1 + i || X[i] != m + 1 + i) return false;
    return true;
}

void printBlock() {
    for (int i = 0; i < K; i++) {
        printf("(");
        for (int j = 0; j < len[i]; j++) printf("%d%s", legl[i][j], j + 1 < len[i] ? "," : "");
        printf(") ");
    }
    printf("\n");
}

// remaining numbers: v, v-1, ..., m+1.  Each leg i still needs len[i]-pos[i] numbers,
// all < its last number.  Feasibility: a leg needing r numbers must have last number > m + r - 1... handled by
// lastNum check: numbers left below lastNum must be >= r.
vector<int> lastNum;

void rec(int v) {
    if (found && !countMode) return;
    nodes++;
    if (v == m) {
        if (!check()) { fprintf(stderr, "CHECK FAILED\n"); exit(1); }
        if (countMode) { cnt++; if (printAll) printBlock(); }
        else { found = true; printf("SAT "); printBlock(); }
        return;
    }
    // prune: every leg with r remaining moves needs r numbers in (m, min(lastNum, v+1))
    for (int i = 0; i < K; i++) {
        int r = len[i] - pos[i];
        if (r == 0) continue;
        int top = min(lastNum[i] - 1, v);
        if (top - m < r) return;
    }
    // total remaining moves equals v - m automatically
    for (int i = 0; i < K; i++) {
        if (pos[i] == len[i]) continue;
        if (pos[i] == 0) {
            // symmetry: unstarted equal legs, only the first one
            bool skip = false;
            for (int j = 0; j < i; j++) if (pos[j] == 0 && len[j] == len[i]) { skip = true; break; }
            if (skip) continue;
            // first move: up from 0 to v
            int x = v;
            if (x > m + N || used[x - m - 1]) continue;
            used[x - m - 1] = 1; legl[i].push_back(x); pos[i]++; int ot = tip[i]; tip[i] = x; int ol = lastNum[i]; lastNum[i] = v;
            rec(v - 1);
            used[x - m - 1] = 0; legl[i].pop_back(); pos[i]--; tip[i] = ot; lastNum[i] = ol;
        } else {
            for (int s = -1; s <= 1; s += 2) {
                int x = tip[i] + s * v;
                if (x < m + 1 || x > m + N || used[x - m - 1]) continue;
                used[x - m - 1] = 1; legl[i].push_back(x); pos[i]++; int ot = tip[i]; tip[i] = x; int ol = lastNum[i]; lastNum[i] = v;
                rec(v - 1);
                used[x - m - 1] = 0; legl[i].pop_back(); pos[i]--; tip[i] = ot; lastNum[i] = ol;
                if (found && !countMode) return;
            }
        }
        if (found && !countMode) return;
    }
}

int main(int argc, char** argv) {
    m = atoi(argv[1]);
    for (int a = 2; a < argc; a++) {
        string s = argv[a];
        if (s == "-c") countMode = true; else if (s == "-p") countMode = printAll = true;
        else if (s == "-eq") { int L = atoi(argv[a + 1]), k = atoi(argv[a + 2]); a += 2; for (int i = 0; i < k; i++) len.push_back(L); }
        else len.push_back(atoi(argv[a]));
    }
    sort(len.rbegin(), len.rend());
    K = len.size(); N = 0; for (int l : len) N += l;
    pos.assign(K, 0); tip.assign(K, 0); legl.assign(K, {}); used.assign(N, 0); lastNum.assign(K, INT_MAX);
    rec(m + N);
    if (countMode) printf("COUNT %lld nodes %lld\n", cnt, nodes);
    else if (!found) printf("UNSAT nodes %lld\n", nodes);
    return 0;
}

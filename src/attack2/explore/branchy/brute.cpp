// Independent exhaustive search for branchy blocks (no CP-SAT).
// Usage: ./brute m a SHAPE k [SHAPE k ...]     shapes: fork star3 star4 star5 broom chair leg2 leg3
// Places the non-leaf arms vertex by vertex (arms of one shape ordered by root label, sibling leaves ordered),
// keeping labels distinct and edge lengths distinct inside [m+1, m+N]; at the end the unused labels must equal
// the unused lengths (they become the a leaves).  Prints the first block found or NONE.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
using namespace std;

struct Arm { vector<int> par; int shapeId; };
int M, A, N, LO, HI;
vector<Arm> arms;
vector<int> flatPar, flatArm, flatIsLeafSib;  // parent as flat index (-1 root), arm id
vector<int> lab;
vector<char> usedL, usedD;
long long nodes = 0;
bool found = false;

vector<int> shapeOf(const string& s) {
    if (s == "leg2") return {-1, 0};
    if (s == "leg3") return {-1, 0, 1};
    if (s == "fork") return {-1, 0, 0};
    if (s == "star3") return {-1, 0, 0, 0};
    if (s == "star4") return {-1, 0, 0, 0, 0};
    if (s == "star5") return {-1, 0, 0, 0, 0, 0};
    if (s == "broom") return {-1, 0, 1, 1};
    if (s == "chair") return {-1, 0, 1, 0};
    fprintf(stderr, "unknown shape %s\n", s.c_str());
    exit(1);
}

int V;
vector<int> prevSib;  // flat index of previous sibling leaf (same parent, both leaves) or -1
vector<int> prevArmRoot;  // for a root: flat index of previous arm's root if same shape, else -1

void rec(int v) {
    if (found) return;
    nodes++;
    if (v == V) {
        for (int x = LO; x <= HI; x++)
            if (!usedL[x] != !usedD[x]) return;  // unused labels must be exactly the unused lengths
        found = true;
        return;
    }
    int p = flatPar[v];
    int lo = LO;
    if (prevSib[v] >= 0) lo = lab[prevSib[v]] + 1;
    if (prevArmRoot[v] >= 0) lo = lab[prevArmRoot[v]] + 1;
    for (int x = lo; x <= HI; x++) {
        if (usedL[x]) continue;
        int d = (p < 0) ? x : abs(x - lab[p]);
        if (d < LO || d > HI || usedD[d]) continue;
        usedL[x] = 1; usedD[d] = 1; lab[v] = x;
        rec(v + 1);
        if (found) return;
        usedL[x] = 0; usedD[d] = 0;
    }
}

int main(int argc, char** argv) {
    M = atoi(argv[1]); A = atoi(argv[2]);
    vector<string> names;
    for (int i = 3; i + 1 < argc; i += 2) {
        int k = atoi(argv[i + 1]);
        for (int j = 0; j < k; j++) { arms.push_back({shapeOf(argv[i]), (i - 3) / 2}); }
    }
    N = A; for (auto& a : arms) N += a.par.size();
    LO = M + 1; HI = M + N;
    V = 0;
    int lastRootOfShape[64]; for (int i = 0; i < 64; i++) lastRootOfShape[i] = -1;
    for (size_t i = 0; i < arms.size(); i++) {
        int base = V;
        auto& P = arms[i].par;
        for (size_t u = 0; u < P.size(); u++) {
            flatPar.push_back(P[u] < 0 ? -1 : base + P[u]);
            flatArm.push_back(i);
            // previous sibling leaf
            int ps = -1;
            bool leafU = true; for (size_t w = 0; w < P.size(); w++) if (P[w] == (int)u) leafU = false;
            if (P[u] >= 0 && leafU) {
                for (int w = (int)u - 1; w >= 1; w--) {
                    bool leafW = true; for (size_t z = 0; z < P.size(); z++) if (P[z] == w) leafW = false;
                    if (P[w] == P[u] && leafW) { ps = base + w; break; }
                }
            }
            prevSib.push_back(ps);
            prevArmRoot.push_back(P[u] < 0 ? lastRootOfShape[arms[i].shapeId] : -1);
            V++;
        }
        lastRootOfShape[arms[i].shapeId] = base;
    }
    lab.assign(V, 0); usedL.assign(HI + 2, 0); usedD.assign(HI + 2, 0);
    rec(0);
    if (found) {
        printf("FOUND");
        int off = 0;
        for (size_t i = 0; i < arms.size(); i++) {
            printf(" |");
            for (size_t u = 0; u < arms[i].par.size(); u++) printf(" %d", lab[off + u]);
            off += arms[i].par.size();
        }
        printf("  leaves:");
        for (int x = LO; x <= HI; x++) if (!usedL[x]) printf(" %d", x);
        printf("  (nodes %lld)\n", nodes);
    } else printf("NONE (nodes %lld)\n", nodes);
}

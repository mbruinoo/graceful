// Partition a set of cells into triples {x, y, x+y} (exhaustive backtracking: the largest free cell is a sum).
// Usage: ./triples MMAX KEXTRA
// For m <= MMAX, 1 <= k <= 2m+KEXTRA: cells [m+1, m+3k] (perfect) and [m+1, m+3k+1] minus {m+3k} (hooked).
// Prints Y/. (? = search capped, undecided) for each and the first partition found; compares with Simpson's conditions (see langford.py).
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int HI;
vector<char> fr;
vector<int> X, Y, Z;
long long nodes, CAP = 400000000LL;
int nfree;
bool rec() {
    if (nfree == 0) return true;
    if (++nodes > CAP) return false;
    int z = HI;
    while (!fr[z]) z--;
    fr[z] = 0; nfree--;
    for (int y = z - 1; 2 * y > z; y--) {   // larger summand first
        int x = z - y;
        if (fr[y] && fr[x]) {
            fr[x] = fr[y] = 0; nfree -= 2;
            X.push_back(x); Y.push_back(y); Z.push_back(z);
            if (rec()) return true;
            X.pop_back(); Y.pop_back(); Z.pop_back();
            fr[x] = fr[y] = 1; nfree += 2;
        }
    }
    fr[z] = 1; nfree++;
    return false;
}
bool simpson(int m, int k, bool hooked) {
    if (!hooked) { if (k < 2 * m + 1) return false; return (m % 2 == 0) ? (k % 4 == 0 || k % 4 == 1) : (k % 4 == 0 || k % 4 == 3); }
    if ((long long)k * (k + 1 - 2 * (m + 1)) + 2 < 0) return false;
    return (m % 2 == 0) ? (k % 4 == 2 || k % 4 == 3) : (k % 4 == 1 || k % 4 == 2);
}
int main(int argc, char** argv) {
    int MMAX = atoi(argv[1]), KX = atoi(argv[2]);
    int bad = 0, undecided = 0;
    for (int m = 0; m <= MMAX; m++)
        for (int k = 1; k <= 2 * m + KX; k++) {
            printf("m=%d k=%d", m, k);
            for (int h = 0; h < 2; h++) {
                HI = m + 3 * k + h;
                fr.assign(HI + 1, 0);
                long long s = 0;
                nfree = 0;
                for (int c = m + 1; c <= HI; c++) if (!(h && c == m + 3 * k)) { fr[c] = 1; s += c; nfree++; }
                X.clear(); Y.clear(); Z.clear(); nodes = 0;
                bool ok = (s % 2 == 0) && rec();   // odd sum: impossible (sum of cells = 2 * sum of roots)
                bool sim = simpson(m, k, h);
                bool capped = !ok && nodes > CAP;  // search abandoned: undecided
                if (ok != sim && !capped) bad++;
                if (capped) undecided++;
                printf(" %s=%s%s", h ? "hooked" : "perfect", capped ? "?" : ok ? "Y" : ".", (ok == sim || capped) ? "" : "!");
                if (ok && k <= 2 * m + 3) {
                    printf(" [");
                    for (size_t i = 0; i < X.size(); i++) printf("%s%d+%d=%d", i ? " " : "", X[i], Y[i], Z[i]);
                    printf("]");
                }
            }
            printf("\n");
            fflush(stdout);
        }
    printf("disagreements with Simpson's conditions: %d; undecided (search capped at %lld nodes): %d\n", bad, CAP, undecided);
}

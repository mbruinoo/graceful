// Referee H: exhaustive search for Proposition 20.2 (README section 20).
// Graceful labellings of S(J,2,M) with the centre at 0 and the mids on the top
// J labels; counts all of them and the layered ones (leaf lengths = 1..JM).
// The mids are the fixed labels JM+J+1..m; every injective choice of hubs is
// tried, then every way to realise the remaining lengths by leaves. Counts are
// of labellings up to swapping whole stems' leaf orders (leaves are sets).
//   g++ -O2 -o <scratch>/layered layered.cpp && <scratch>/layered J M
#include <bits/stdc++.h>
using namespace std;
int J, M, m, top;
vector<int> hub, cap;
vector<char> usedLab, usedLen;
long long all_ = 0, layered = 0;
vector<int> leafLens;

void leaves(int L) {           // realise every unused length <= L by a leaf
    while (L > 0 && usedLen[L]) L--;
    if (L == 0) {
        all_++;
        bool lay = true;
        for (int x : leafLens) if (x > J * M) lay = false;
        if (lay) layered++;
        return;
    }
    for (int i = 0; i < J; i++) {
        if (cap[i] == 0) continue;
        for (int s = -1; s <= 1; s += 2) {
            int b = hub[i] + s * L;
            if (b < 1 || b > top || usedLab[b]) continue;
            usedLab[b] = 1; usedLen[L] = 1; cap[i]--; leafLens.push_back(L);
            leaves(L - 1);
            usedLab[b] = 0; usedLen[L] = 0; cap[i]++; leafLens.pop_back();
        }
    }
}

void hubs(int i) {
    if (i == J) { leaves(m); return; }
    int mid = J * M + J + 1 + i;
    for (int h = 1; h <= top; h++) {
        int L = mid - h;
        if (usedLab[h] || usedLen[L]) continue;
        usedLab[h] = 1; usedLen[L] = 1; hub[i] = h;
        hubs(i + 1);
        usedLab[h] = 0; usedLen[L] = 0;
    }
}

int main(int argc, char** argv) {
    J = atoi(argv[1]); M = atoi(argv[2]);
    m = J * (M + 2); top = J * M + J;
    hub.assign(J, 0); cap.assign(J, M);
    usedLab.assign(m + 1, 0); usedLen.assign(m + 1, 0);
    usedLab[0] = 1;
    for (int i = 1; i <= J; i++) { usedLab[top + i] = 1; usedLen[top + i] = 1; }
    hubs(0);
    printf("J=%d M=%d m=%d  graceful(centre 0, mids on top)=%lld  layered=%lld  J(J-1)/4 integer=%d\n",
           J, M, m, all_, layered, (J * (J - 1)) % 4 == 0);
}

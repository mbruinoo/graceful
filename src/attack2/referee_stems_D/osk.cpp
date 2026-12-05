// Referee D: count oriented Skolem sequences of order J from the definition.
// Prints: #Skolem sequences, #oriented (sequence, marking) pairs,
//         #Skolem sequences admitting at least one marking.
// Usage: ./osk J [print]   (with a second argument, prints each oriented sequence as i a b mark ...)
#include <cstdio>
#include <cstdlib>
int J, A[64], B[64], pos[64];
long long nsk = 0, nor = 0, nsq = 0;
int PR = 0; char MK[64];
long long marks(int i, unsigned long long used) {
    if (i > J) {
        if (PR) { for (int k = 1; k <= J; k++) printf("%d %d %d %c ", k, A[k], B[k], MK[k]); printf("\n"); }
        return 1;
    }
    long long c = 0;
    int v1 = B[i], v2 = B[i] + i;
    if (v1 >= J + 1 && v1 <= 2 * J && !(used >> v1 & 1)) MK[i] = 'L', c += marks(i + 1, used | 1ULL << v1);
    if (v2 >= J + 1 && v2 <= 2 * J && !(used >> v2 & 1)) MK[i] = 'U', c += marks(i + 1, used | 1ULL << v2);
    return c;
}
void place(int i) {
    if (i == 0) {
        nsk++;
        long long c = marks(1, 0);
        nor += c;
        if (c) nsq++;
        return;
    }
    for (int a = 1; a + i <= 2 * J; a++) {
        int b = a + i;
        if (pos[a] || pos[b]) continue;
        pos[a] = pos[b] = i; A[i] = a; B[i] = b;
        place(i - 1);
        pos[a] = pos[b] = 0;
    }
}
int main(int argc, char** argv) {
    J = atoi(argv[1]); PR = argc > 2;
    place(J);
    if (!PR) printf("J=%d skolem=%lld oriented=%lld skolem_with_orientation=%lld\n", J, nsk, nor, nsq);
}

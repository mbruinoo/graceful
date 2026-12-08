# [E1] Check the queue model and the ruler form against real placements (Lemma IC checked from scratch).
# Random star seeds, random gap, random words.  Usage: python3 check_queue.py TRIALS SEED
import random, sys
from conv import insert, star_seed, Illegal

def trial(R):
    D = R.randint(3, 14); r = R.randint(2, (D + 1) // 2); g = r
    P, lab = star_seed(0, list(range(1, D + 1)))
    nxt = D + 1
    Lq = [lab[x] for x in range(g - r, g)]            # head = index 0 = label g-r
    Rq = [lab[x] for x in range(g + r - 1, g - 1, -1)] # head = label g+r-1
    pL = pR = 0
    word = [R.choice('ab') for _ in range(R.randint(1, 40))]
    parent = {}
    for s in word:
        w = nxt; nxt += 1
        recv_lab = g - r if s == 'a' else g + r - 1
        head = Lq[pL] if s == 'a' else Rq[pR]
        if lab[recv_lab] != head: return f'queue model disagrees: label {recv_lab} has {lab[recv_lab]}, model {head}'
        P, lab, r2 = insert(P, lab, g, recv_lab, w)
        parent[w] = head
        if s == 'a': Rq.append(w); pR += 1
        else: Lq.append(w); pL += 1; g += 1
    # ruler form: blocks of the word
    blocks = []
    for s in word:
        if blocks and blocks[-1][0] == s: blocks[-1][1] += 1
        else: blocks.append([s, 1])
    if blocks[0][0] == 'b': blocks.insert(0, ['a', 0])
    a = [c for s, c in blocks if s == 'a']; b = [c for s, c in blocks if s == 'b']
    # fed vertices from the queue model replay
    Lq2 = [0] + list(range(1, r)); Rq2 = list(range(2 * r - 1, r - 1, -1))
    # u_i = L position B_{i-1}, w_t = R position A_t ; predicted parent of w_t (t>=1) and u_{t+1}
    A = [0]; [A.append(A[-1] + x) for x in a]
    B = [0]; [B.append(B[-1] + x) for x in b]
    # actual lists after the run
    Lfull, Rfull = Lq, Rq
    for t in range(1, len(b) + 1):           # w_t exists iff b_t block exists
        if t >= len(A): break
        wv = Rfull[A[t]]
        # predicted parent: u_i with A_{i-1} <= A_t - r < A_i
        x = A[t] - r
        if x < 0: continue
        i = max(j for j in range(1, len(A)) if A[j - 1] <= x)
        if not (x < A[i]): return 'ruler: no interval'
        ui = Lfull[B[i - 1]]
        if parent.get(wv) != ui: return f'ruler (w side) wrong: w_{t}={wv} parent {parent.get(wv)} predicted {ui}'
    for t in range(1, len(a)):
        if t >= len(B): break
        uv = Lfull[B[t]]
        x = B[t] - r
        if x < 0: continue
        i = max(j for j in range(1, len(B)) if B[j - 1] <= x)
        if not (x < B[i]): return 'ruler: no interval (u side)'
        wi = Rfull[A[i]]
        if parent.get(uv) != wi: return f'ruler (u side) wrong: u_{t+1}={uv} parent {parent.get(uv)} predicted {wi}'
    return None

if __name__ == '__main__':
    T = int(sys.argv[1]); R = random.Random(int(sys.argv[2])); bad = 0
    for k in range(T):
        try:
            e = trial(R)
        except Illegal as ex:
            e = 'illegal: ' + str(ex)
        if e: bad += 1; print('BAD', k, e)
    print(f'{T} random runs on star seeds: {bad} disagreements (queue model, ruler form, Lemma IC)')

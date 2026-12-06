"""Independent exhaustive check for spiders S(L,2,1): enumerate the leaf label a, the 2-leg labels b, c,
then search the long leg (a walk from 0 using the remaining numbers in decreasing order) by DFS.
Usage: python3 check_LT21.py L"""
import sys
sys.setrecursionlimit(10000)
def longleg(nums, free, m):
    # nums: decreasing list of numbers; free: set of labels to visit exactly
    def dfs(i, pos):
        if i == len(nums): return [] 
        w = nums[i]
        for x in (pos + w, pos - w):
            if 1 <= x <= m and x in free:
                free.remove(x)
                r = dfs(i + 1, x)
                free.add(x)
                if r is not None: return [x] + r
        return None
    return dfs(0, 0)
L = int(sys.argv[1]); m = L + 3; sols = 0
for a in range(1, m + 1):                     # leaf: number a, label a
    for b in range(1, m + 1):                 # 2-leg first edge: number b, label b
        if b == a: continue
        for c in range(1, m + 1):             # second label c, number |c-b| < b
            w = abs(c - b)
            if c in (a, b) or not (0 < w < b) or w == a: continue
            used_nums = {a, b, w}
            if len(used_nums) < 3: continue
            nums = [x for x in range(m, 0, -1) if x not in used_nums]
            free = set(range(1, m + 1)) - {a, b, c}
            r = longleg(nums, free, m)
            if r is not None:
                sols += 1
                if sols == 1: print("deal: leaf", a, " leg2", b, c, " long", r)
print("L=%d m=%d deals found=%d" % (L, m, sols))

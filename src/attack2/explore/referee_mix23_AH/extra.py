"""Extra lift tests: lift every frame-Phi Rot3 block (m<=60) twice, and the m=0 leg (2,1)."""
import importlib.util, sys
spec = importlib.util.spec_from_file_location("chk", "check.py")
src = open("check.py").read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "check.py", "exec"), ns)
cnt = 0; fr = 0
for m in range(1, 61):
    for n in range(1, m+1):
        if 7*n < 6*m+3: continue
        legs = ns['rot3'](m, n)
        if not ns['in_frame'](m, legs): continue
        fr += 1
        mm, L = m, legs
        for _ in range(2):
            mm, L = ns['lift'](mm, L); ns['check_block'](mm, L); assert ns['in_frame'](mm, L); cnt += 1
print("frame-Phi Rot3 blocks m<=60:", fr, "lifted blocks checked:", cnt)
mm, L = 0, [(2, 1)]
ns['check_block'](0, L); assert ns['in_frame'](0, L)
for _ in range(4):
    mm, L = ns['lift'](mm, L); E, O = ns['check_block'](mm, L); assert ns['in_frame'](mm, L)
    print((mm, E, O, len(L), ns['c_fast'](mm)))

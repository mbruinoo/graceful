"""Print a banana placement as a label line: for each label, role and stem index."""
def show(st):
    m = sum(len(s[2]) + 2 for s in st)
    role = {0: 'C'}
    for i, (x, h, L) in enumerate(st):
        role[x] = 'X%d' % i; role[h] = 'H%d' % i
        for l in L: role[l] = '%d' % i
    print(' '.join(role[v] for v in range(m + 1)))
    for i, (x, h, L) in enumerate(st):
        print('  stem%d M=%d mid %d hub %d  xh=%d  leaves %s lens %s' % (i, len(L), x, h, abs(x - h), L, sorted(abs(l - h) for l in L)))

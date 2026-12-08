# showlab.py : read dlmin output lines for spiders "spA_B_C" (centre 0, legs numbered consecutively as gen.py),
# print each leg's labels from the centre outwards, plus the edge lengths.
import sys
for line in open(sys.argv[1]):
    tag = line.split()[0]; legs = list(map(int, tag[2:].split('_')))
    fm = [int(x) for x in line.split('final=')[1].strip().strip(',').split(',')]
    lab = {v: i for i, v in enumerate(fm)}; m = len(fm) - 1
    print(line.split(' steps=')[0])
    print('  centre', lab[0])
    nxt = 1
    for L in legs:
        seq = [lab[nxt + i] for i in range(L)]; nxt += L
        prev = lab[0]; lens = []
        for x in seq: lens.append(abs(x - prev)); prev = x
        print(f'  leg {L:3d}: labels', seq); print('            lens  ', lens)

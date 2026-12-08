# draw.py a b : the chain for S(a, b, b+1) drawn on the rail, one picture per placement, largest first.
# Each edge is a bracket from its low label to its high label, one row per length (longest on top).
# Rail marks: L = low block [0, b], A = leg-A block, C = centre, H = high block; * = the two tips deleted next.
import sys
from check import layer, compZ, path_edges, compact, Z, ceil2

W = 3
def picture(E, marks, star=()):
    m = len(E); rows = []
    for d in range(m, 0, -1):
        lo = [min(x, y) for x, y in E if abs(x - y) == d][0]
        s = ' ' * (W * lo) + '[' + '-' * (W * d - 1) + ']'
        rows.append(f'  {d:3d} ' + s)
    rows.append('      ' + ''.join(f'{x:<{W}d}' for x in range(m + 1)))
    rows.append('      ' + ''.join(f'{("*" if x in star else marks.get(x, ".")):<{W}s}' for x in range(m + 1)))
    return '\n'.join(rows)

def main(a, b):
    TE = path_edges(compZ(a))
    for k in range(b, -1, -1):
        E, C, m, B, Cc = layer(TE, a, k)
        marks = {x: 'L' for x in range(k + 1)}; marks.update({x: 'A' for x in range(k + 1, C)}); marks[C] = 'C'
        marks.update({x: 'H' for x in range(C + 1, m + 1)})
        tips = (B[-1], Cc[-1]) if k else ()
        print(f'T_{k} = L({a},{k},{k+1}),  m = {m},  C = {C};  leg B {B}, leg C {Cc}'
              + (f';  next: delete tips X = {min(tips)}, Y = {max(tips)}' if k else ';  this is the path Z(a+1)'))
        print(picture(E, marks, tips)); print()
    seq = Z(a + 1)
    while len(seq) > 3:
        ends = sorted((seq[0], seq[-1]))
        print(f'path {seq};  next: delete ends {ends[0]}, {ends[1]}')
        print(picture(path_edges(seq), {}, ends)); print()
        inner = seq[1:-1]; r = {x: i for i, x in enumerate(sorted(inner))}; seq = [r[x] for x in inner]
    print(f'seed {seq}')
    print(picture(path_edges(seq), {}))

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))

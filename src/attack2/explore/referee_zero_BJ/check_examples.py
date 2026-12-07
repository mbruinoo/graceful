"""Check the worked examples in REPORT section 2 as edge lists of labels."""
def lengths(edges):
    return sorted(abs(x - y) for x, y in edges)


def ok(name, edges, m):
    labs = sorted({x for e in edges for x in e})
    good = lengths(edges) == list(range(1, m + 1)) and labs == list(range(m + 1)) and len(edges) == m
    print(f"{name}: lengths {lengths(edges)} labels ok={labs == list(range(m+1))} -> {'OK' if good else 'BAD'}")


# 2.1 path a-b-c-d labels 0,3,1,2 ; after peel b,c,d = 0,2,1
ok("2.1 path", [(0, 3), (3, 1), (1, 2)], 3)
ok("2.1 peeled", [(0, 2), (2, 1)], 2)
# 2.2(b): v=0, p1=4, w=1, leaves 3,2
ok("2.2b", [(0, 4), (4, 1), (1, 3), (1, 2)], 4)
# 2.3 D(4,3): w=0, centre 9 leaves 1,2,4,5 ; centre 6 leaves 3,7,8
ok("2.3 D(4,3)", [(0, 9), (0, 6), (9, 1), (9, 2), (9, 4), (9, 5), (6, 3), (6, 7), (6, 8)], 9)
# 2.6 example
ok("2.6 a=2,k=1", [(5, 0), (5, 1), (1, 4), (0, 6), (0, 7), (5, 3), (3, 2)], 7)
# 2.7 example: v,p1,x,y = 0,11,10,1; w=3; centre 9 leaves 2,4,6,8; centre 7 leaf 5
ok("2.7 D'(4,1,2)+leg", [(0, 11), (0, 10), (10, 1), (11, 3), (3, 9), (3, 7), (9, 2), (9, 4), (9, 6), (9, 8), (7, 5)], 11)

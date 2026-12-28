#!/usr/bin/env python3
# thresh.py: X|0^k|Y -> X|0^(k+2)|Y, alpha requests, as the arms X, Y grow: at which k is a request lost even with any shift?
# Budget-outs never count as losses, so the lists are lower bounds.
import os
os.environ.setdefault('BUD', '100000')
__dir = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(__dir, 'afam.py')).read().split("for X in")[0])
for X, Y, top in (('11', '11', 24), ('11', '222', 24), ('111', '222', 22), ('22', '333', 22), ('111', '2222', 20), ('222', '2222', 20), ('11', '6666', 20)):
    s = sum(int(d) + 1 for d in X + Y)
    fam('arm nodes %2d: %s|0^k|%s, k < %d' % (s, X, Y, top), lambda k: X + '|' + '0' * k + '|' + Y, lambda k: X + '|' + '0' * (k + 2) + '|' + Y, range(1, top))

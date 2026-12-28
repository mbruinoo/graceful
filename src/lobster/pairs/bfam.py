#!/usr/bin/env python3
# bfam.py: a branch with k leaves gets two more, between or beside fixed neighbours.
import os
__dir = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(__dir, 'afam.py')).read().split("for X in")[0])
for X, Y in (('1', '1'), ('11', '1'), ('11', '11'), ('0', '11'), ('00', '22'), ('1', '222'), ('11', '222')):
    for t in ('%s|K|%s', '%s|1K|%s'):
        L = lambda k: t % (X, Y)
        fam('%s|%s|%s' % (X, t.split('|')[1], Y), lambda k: t.replace('K', str(k)) % (X, Y), lambda k: t.replace('K', str(k + 2)) % (X, Y), range(0, 8))

"""Control for the 'earlier families keep their V' test: the same test run over ALL places (later ones too) must fire."""
src=open('lemma1.py').read().replace("s.order[:s.order.index(bad)]","s.order")
ns={'__name__':'x'}; exec(src,ns)
body=open('run1.py').read().replace("from lemma1 import *","globals().update(ns)")
exec(body)

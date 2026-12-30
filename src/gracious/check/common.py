"""Reading the certificate. Written from CERTIFICATE.md only."""
import gzip, json

def parse_forest(s):
    """'(()())()' -> tuple of branches; a branch is the sorted tuple of its child branches.
    Returns (branches in text order, unsorted)."""
    pos = 0
    def branch():
        nonlocal pos
        assert s[pos] == '('
        pos += 1
        kids = []
        while s[pos] == '(':
            kids.append(branch())
        assert s[pos] == ')'
        pos += 1
        return tuple(kids)
    out = []
    while pos < len(s):
        out.append(branch())
    return out

def canon(b):
    return tuple(sorted(canon(c) for c in b))

def size(b):
    return 1 + sum(size(c) for c in b)

def load(path):
    with gzip.open(path, 'rt') as f:
        return [json.loads(l) for l in f if l.strip()]

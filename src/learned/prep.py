"""text positions -> tensors. python3 prep.py in.txt out.pt"""
import sys
from model import Data, parse
def states():
    for line in open(sys.argv[1]):
        if line.strip() and line.endswith("\n"):
            yield parse(line)
Data(states()).save(sys.argv[2])

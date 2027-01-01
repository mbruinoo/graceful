"""Feeds spread.cpp.  python3 spread.py <binary> n"""
import sys, subprocess
from trees import *
n = int(sys.argv[2]); P = path(n)
T = [P] + [s for s in all_trees(n)[n] if s != P]
sys.stdout.write(subprocess.run([sys.argv[1]], input="".join(line(s) + "\n" for s in T), capture_output=True, text=True, check=True).stdout)

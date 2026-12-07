#!/usr/bin/env python3
"""Solver coverage of the even k only (odd k are explicit): wraps solvebatch logic.
Usage: evenbatch.py m kmax time"""
import sys, json, os, subprocess
sys.dont_write_bytecode = True
m, kmax, tl = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
for k in range(2 * m + 2, kmax + 1, 2):
    subprocess.run([sys.executable, "solvebatch.py", str(m), str(k), str(k), tl, "1"])

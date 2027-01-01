#!/bin/sh
# about two minutes, one thread, nothing is written
cd "$(dirname "$0")" && python3 -B constants.py && python3 -B fit.py && python3 -B opening.py

#!/bin/sh
cd "$(dirname "$0")" && python3 facts.py && python3 run.py && echo ALL PASSED

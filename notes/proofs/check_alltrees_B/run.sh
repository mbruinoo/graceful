#!/bin/sh
cd "$(dirname "$0")" && python3 preprint.py && python3 proof.py && echo ALL PASSED

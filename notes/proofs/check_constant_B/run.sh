#!/bin/sh
cd "$(dirname "$0")" || exit 1
python3 check.py lemmas && python3 check.py main && python3 check.py controls

#!/bin/sh
# usage: sh run.sh [largest n, default 11]
exec python3 -I "$(dirname "$0")/check.py" "${1:-11}"

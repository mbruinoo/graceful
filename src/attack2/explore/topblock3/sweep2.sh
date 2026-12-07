#!/bin/bash
# usage: sweep2.sh "<instances>" "<tests>" time types...
I="$1"; T="$2"; tm="$3"; shift 3
for ty in "$@"; do timeout $((tm+120)) python3 runparam2.py "$ty" "$I" "$T" $tm 2>&1 | grep -v '^{' ; done

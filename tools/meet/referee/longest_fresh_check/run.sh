#!/bin/sh
# python3 only, one thread. From any folder.
set -e
d=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1
python3 "$d/size.py"
python3 "$d/step7.py"
python3 "$d/step6.py"
echo ALL PASS

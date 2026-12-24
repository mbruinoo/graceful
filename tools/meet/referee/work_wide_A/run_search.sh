#!/bin/bash
# search-only base, sizes given; logs appended
for n in "$@"; do out/base $n 60 30000 out/open$n.txt 2>out/base$n.err >> out/base.log; done

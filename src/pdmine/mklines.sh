#!/bin/bash
# mklines.sh: builds out/lines from referee B's exact enumerator plines.cpp, patched to print EVERY P line of every tree it is given ("TREE x FOUND slots", for stepchk and check.py)
sed -e 's/struct S{int n;/struct S{int n;string src;/' -e 's/void init(const string&s){/void init(const string\&s){src=s;/' -e 's/if(!plines++)w.assign(lab,lab+n);/if(!plines++)w.assign(lab,lab+n);{string z=src+" x FOUND";for(int i=0;i<n;i++)z+=" "+to_string(lab[i]);z+="\\n";fwrite(z.data(),1,z.size(),stdout);}/' ../../tools/meet/referee/work_glue_B/plines.cpp > out/lines.cpp
g++ -O3 -march=native -pthread -w -o out/lines out/lines.cpp

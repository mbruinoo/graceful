# Checks of LONG_ARMS_3.md, one command: sh src/lobster/longarms3/run.sh
# For every saved certificate in certs/: build a real tree of that shape from it, label it, test the alpha-labelling
# from the definition. No search. To search again: sh src/lobster/longarms3/search.sh
set -e
cd "$(dirname "$0")"
g++ -O3 -std=c++17 -o rough rough.cpp
ls certs/*.txt | xargs -P4 -n1 sh -c 'b=$(basename $0 .txt); shape=${b%%_*}; r=${b#*_}; LOAD=$0 ./rough $shape ${r%_*} 3 3 1 1 ${r#*_}'
rm -f rough

# sh build.sh DIR : the programs used by loop.py, in DIR.
set -e
D=$1; here=$(cd "$(dirname "$0")" && pwd); mkdir -p "$D"; (cd "$here" && python3 ../moves/gen.py)
F="-O3 -march=native -pthread -std=c++17"
g++ $F -o "$D/walk" "$here/walk.cpp"; g++ $F -o "$D/fix" "$here/../auto/fix.cpp"; g++ $F -o "$D/mid" "$here/mid.cpp"; g++ $F -o "$D/ast" "$here/ast.cpp"; g++ $F -I "$here" -o "$D/astb" "$here/astb.cpp"
for p in ../bare/ask ../auto/whole; do n=$(basename $p); sed 's#"../moves/se128.h"#"se128.h"#' "$here/$p.cpp" > "$D/$n.cpp"; cp "$here/se128.h" "$D/"; g++ $F -o "$D/$n" "$D/$n.cpp"; done
rm "$here/se128.h"

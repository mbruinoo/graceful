"""All rootings of one tree written with brackets, in game.cpp's canonical form. python3 rootings.py "((()())())" """
import sys
adj = [[]]; st = [0]
for ch in sys.argv[1][1:-1]:
    if ch == "(":
        v = len(adj); adj.append([st[-1]]); adj[st[-1]].append(v); st.append(v)
    else:
        st.pop()
def canon(v, up):
    return "(" + "".join(sorted(canon(w, v) for w in adj[v] if w != up)) + ")"
print("\n".join(sorted({canon(v, -1) for v in range(len(adj))})))

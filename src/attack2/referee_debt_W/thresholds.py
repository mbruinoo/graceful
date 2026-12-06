# Referee W: which k force D >= k/16 under each form of the final inequality (integer D).
import math
forms = {
 "stated: k <= 4D+3+sqrt(8k(D+2))": lambda k,D: k <= 4*D+3+math.sqrt(8*k*(D+2)),
 "repaired: k <= 4D+5+sqrt(4(D+1)(2k-1)+4)": lambda k,D: k <= 4*D+5+math.sqrt(4*(D+1)*(2*k-1)+4),
 "raw step 8 (t=k-4D-3, t<2 or t^2/4-t <= (D+1)(2k-1))": lambda k,D: (lambda t: t < 2 or t*t/4-t <= (D+1)*(2*k-1))(k-4*D-3),
}
for name, f in forms.items():
    bad = [k for k in range(1, 5000) if any(D < k/16 and f(k, D) for D in range(k))]
    print(name, "| last k allowing D < k/16:", max(bad), "| least D at k=18:", min(D for D in range(18) if f(18, D)))
print("(2-sqrt3)/4 =", (2-math.sqrt(3))/4)

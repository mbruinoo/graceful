import sys
def spider(legs):
    e=[];nxt=1
    for L in legs:
        prev=0
        for _ in range(L):
            e.append((prev,nxt));prev=nxt;nxt+=1
    return e
for legs in [(2,2,10),(6,13,20),(5,20,26),(5,16,33)]:
    print("S"+"_".join(map(str,legs)), " ".join(f"{u} {v}" for u,v in spider(legs)))

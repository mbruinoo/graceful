import sys,random
n,N,seed=map(int,sys.argv[1:4]);random.seed(seed)
units=["1","01","10","001","100","1101","0010","1001","11011"]
for _ in range(N):  # adversarial: up to 4 stretches of one repeated unit
    while 1:
        k=random.randint(1,4);w=""
        cuts=sorted(random.random() for _ in range(k-1))+[1]
        for c in cuts:
            u=random.choice(units)
            while len(w)+w.count("1")<c*n: w+=u if random.random()>.03 else random.choice("01")
        while len(w)+w.count("1")>n: w=w[:-1]
        if len(w)+w.count("1")<n:w+="0"
        if "000" not in w and len(w)+w.count("1")==n:break
    print(w)

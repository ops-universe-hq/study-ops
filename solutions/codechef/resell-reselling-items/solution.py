for _ in range(int(input())):
    a,b=map(int,input().split())
    v=sorted(map(int,input().split()),reverse=True)
    print(sum(max(0,x-(5 if i<b else 10)) for i,x in enumerate(v)))

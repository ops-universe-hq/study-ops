input()
a=list(map(int,input().split()))
x=int(input())
p=[i for i,v in enumerate(a) if v==x]
print(p[1] if len(p)>1 else -1-len(p))

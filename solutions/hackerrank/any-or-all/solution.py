input()
v=input().split()
print(all(int(x)>0 for x in v) and any(x==x[::-1] for x in v))

input()
a=sorted(set(map(int,input().split())))
if len(a)==1:
    print(0)
    raise SystemExit
b=(a[0]^a[-1]).bit_length()-1
left={x for x in a if not (x>>b)&1}
right=set(a)-left
ans=0
for i in range(b,-1,-1):
    l={x>>i for x in left}
    ans*=2
    if not any(((x>>i)^ans) in l for x in right): ans+=1
print(ans)

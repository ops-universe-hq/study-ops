import sys
read=sys.stdin.buffer.readline
n=int(read())
p=[-1]*(n+1)
def root(x):
    while p[x]>=0: x=p[x]
    return x
for _ in range(n-1):
    u,v,c=read().split()
    if c==b'b':
        a,b=root(int(u)),root(int(v))
        if p[a]>p[b]: a,b=b,a
        p[a]+=p[b]
        p[b]=a
one=two=three=0
for v in p[1:]:
    if v<0:
        three-=v*two
        two-=v*one
        one-=v
print(three%1000000007)

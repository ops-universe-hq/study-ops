from collections import Counter
M=1000000007
N=8192
p=[0,0]+[1]*(N-2)
for i in range(2,91):
    if p[i]:
        for j in range(i*i,N,i): p[j]=0
h=1
while h<N:
    for i in range(0,N,2*h):
        for j in range(i,i+h):
            p[j],p[j+h]=p[j]+p[j+h],p[j]-p[j+h]
    h*=2
bits=[0]*13
for i in range(N):
    for j in range(13):
        if i>>j&1: bits[j]|=1<<i
for _ in range(int(input())):
    input()
    groups={}
    odd=0
    for x,c in Counter(map(int,input().split())).items():
        groups[c]=groups.get(c,0)|(1<<x)
        if c%2: odd|=1<<x
    masks=[0]
    for b in bits: masks.extend([v^b for v in masks])
    ans=0
    for mask,weight in zip(masks,p):
        if mask&odd or not weight: continue
        for c,g in groups.items():
            weight=weight*pow(c+1,(g & ~mask).bit_count(),M)%M
        ans+=weight
    print(ans*pow(N,M-2,M)%M)

import sys
from functools import cmp_to_key
from bisect import bisect_left
from array import array
read=sys.stdin.buffer.readline
n,q=map(int,read().split())
s=read().strip()
P=1000000007
h=[0]
powers=[1]
length=[-1,0]
link=[0,0]
count=[0,0]
edges=[{},{}]
start=[0,0]
u=1
for i,c in enumerate(s):
    h.append((100001*h[-1]+c)%P)
    powers.append(powers[-1]*100001%P)
    while i<=length[u] or s[i-1-length[u]]!=c:
        u=link[u]
    if c not in edges[u]:
        v=len(length)
        length.append(length[u]+2)
        start.append(i-length[-1]+1)
        count.append(0)
        edges.append({})
        edges[u][c]=v
        if length[v]==1:
            link.append(1)
        else:
            z=link[u]
            while i<=length[z] or s[i-1-length[z]]!=c:
                z=link[z]
            link.append(edges[z][c])
    u=edges[u][c]
    count[u]+=1
for i in range(len(length)-1,1,-1):
    count[link[i]]+=count[i]
del edges,link
ranks=[s]
d=1
while 2*d<=max(length):
    row=ranks[-1]
    keys=[a*(n+256)+b for a,b in zip(row,row[d:])]
    order={v:i for i,v in enumerate(sorted(set(keys)))}
    ranks.append(array('I',map(order.get,keys)))
    d*=2
def compare(i,j):
    a,b=start[i],start[j]
    m=min(length[i],length[j])
    k=m.bit_length()-1
    row=ranks[k]
    offset=m-(1<<k)
    return row[a]-row[b] or row[a+offset]-row[b+offset] or length[i]-length[j]
ends=[]
hashes=[]
total=0
for i in sorted(range(2,len(length)),key=cmp_to_key(compare)):
    total+=count[i]
    ends.append(total)
    l=start[i]
    m=length[i]
    hashes.append((h[l+m]-h[l]*powers[m])%P)
hashes.append(-1)
print(*(hashes[bisect_left(ends,int(read()))] for _ in range(q)),sep='\n')

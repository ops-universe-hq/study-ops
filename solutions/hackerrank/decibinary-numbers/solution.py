import sys
from bisect import bisect_left
from itertools import accumulate
def solve():
    N=300001
    rows=[[1]+[0]*(N-1)]
    w=1
    while w<N:
        a=rows[-1]
        b=a.copy()
        for i in range(w,min(N,10*w)): b[i]+=b[i-w]
        for i in range(10*w,N): b[i]+=b[i-w]-a[i-10*w]
        rows.append(b)
        w*=2
    pref=list(accumulate(rows[-1]))
    it=iter(map(int,sys.stdin.buffer.read().split()))
    out=[]
    for _ in range(next(it)):
        k=next(it)
        v=bisect_left(pref,k)
        if v: k-=pref[v-1]
        ans=0
        for j in range(v.bit_length()-1,-1,-1):
            a=rows[j]
            w=1<<j
            digit=0
            while k>a[v]:
                k-=a[v]
                v-=w
                digit+=1
            ans=10*ans+digit
        out.append(str(ans))
    print('\n'.join(out))
solve()

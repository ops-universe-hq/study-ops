import sys
from bisect import bisect_right
def solve():
    n,*a=map(int,sys.stdin.buffer.read().split())
    a=[v for v in a if v!=1]
    m=len(a)
    ans=(n-m)*(n+m-1)//2
    if m<2: return ans
    st=[]
    def combine(v,x,y):
        nonlocal ans
        if len(x)<len(y): x,y=y,x
        if y:
            for t in y:
                if t*x[0]>v: break
                ans+=bisect_right(x,v//t)
            x.extend(y)
            x.sort()
        if v<=limit: x.append(v)
        return x
    limit=max(a)//min(a)
    for v in a:
        sub=[]
        while st and st[-1][0]<=v:
            w,l=st.pop()
            sub=combine(w,l,sub)
        st.append((v,sub))
    sub=[]
    while st:
        w,l=st.pop()
        sub=combine(w,l,sub)
    return ans
print(solve())

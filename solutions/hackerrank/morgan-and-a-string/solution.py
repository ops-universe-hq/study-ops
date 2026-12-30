def ranks(s):
    n=len(s)
    a=list(range(n))
    r=list(map(ord,s))
    k=1
    while k<n:
        pairs=list(zip(r,r[k:]+[-1]*k))
        a.sort(key=pairs.__getitem__)
        t=[0]*n
        for i,j in zip(a,a[1:]):
            t[j]=t[i]+(pairs[i]!=pairs[j])
        r=t
        if r[a[-1]]==n-1: break
        k*=2
    return a,r
for _ in range(int(input())):
    a,b=input().strip(),input().strip()
    n,m=len(a),len(b)
    _,r=ranks(a+'{'+b+'|')
    i=j=0
    out=[]
    while i<n and j<m:
        if r[i]<r[n+1+j]:
            out.append(a[i])
            i+=1
        else:
            out.append(b[j])
            j+=1
    print(''.join(out)+a[i:]+b[j:])

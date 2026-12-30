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
    s=input().strip()
    k=int(input())
    n=len(s)
    a,r=ranks(s)
    lcp=[0]*n
    h=0
    for i in range(n):
        if not r[i]:
            h=0
            continue
        j=a[r[i]-1]
        while max(i,j)+h<n and s[i+h]==s[j+h]: h+=1
        lcp[r[i]]=h
        h=max(0,h-1)
    for i,h in zip(a,lcp):
        x=n-i
        size=(x*(x+1)-h*(h+1))//2
        if k>size:
            k-=size
            continue
        while k>h+1:
            h+=1
            k-=h
        print(s[i+k-1])
        break

def solve(a,b):
    n=len(a)
    if a==b:
        print(0)
        return
    A={i for i in range(1,n) if a[i-1]!=a[i]}
    B={i for i in range(1,n) if b[i-1]!=b[i]}
    if not A or not B:
        print(-1)
        return
    ops=[]
    first=a[0]!=b[0]
    if not A&B:
        i=min(A)
        j=min(B)
        if i<j:
            ops.append((1,j))
            first=not first
        else:
            ops.append((j+1,n))
        A.add(j)
    pivot=min(A&B)
    for j in A^B:
        if j<pivot:
            ops.append((j+1,n))
        else:
            ops.append((1,j))
            first=not first
    if first:ops.append((1,n))
    print(len(ops))
    for l,r in ops:print(l,r)
for _ in range(int(input())):
    input()
    solve(input().strip(),input().strip())

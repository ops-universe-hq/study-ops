import sys
input=sys.stdin.buffer.readline
P=998244353
def solve(B):
    n=len(B)
    B.sort()
    prod=1
    odd=1
    for b in B:
        prod=prod*b%P
        odd&=b
    ans=(prod-(-1)**n*odd)*((P+1)//2)%P
    D=n-2
    width=2*n
    f=[1]+[0]*(width-1)
    for _ in B:
        for j in range(1,width):
            f[j]=(f[j]+f[j-1])%P
    prev=[0]*width
    idx=0
    inv=[1]+[pow(i,P-2,P) for i in range(1,n+1)]
    for v in range(1,n):
        while idx<n and B[idx]<v:
            b=B[idx]
            for j in range(width-1,b-1,-1):
                f[j]=(f[j]-f[j-b])%P
            idx+=1
        cur=f.copy()
        coef=1
        for k in range(1,min(n-idx,(width-1)//v)+1):
            coef=-coef*(n-idx-k+1)%P*inv[k]%P
            for j in range(k*v,width):
                cur[j]=(cur[j]+coef*f[j-k*v])%P
        top=D+v-1
        for j in range(top+1):
            if (n+j)%2==0:ans+=cur[j]-prev[j]
            elif j<top:ans-=cur[j]-prev[j]
        prev=cur
    for b in B:
        if b<n:continue
        ev=b//2-(n-1)//2
        od=b-n+1-ev
        for j in range(D+1):
            ways=f[j]-(f[j-1] if j else 0)
            plus,minus=(ev,od) if (n-1+j)%2==0 else (od,ev)
            ans+=ways*(plus-(minus if j<D else 0))
    return ans%P
for _ in range(int(input())):
    input()
    print(solve(list(map(int,input().split()))))

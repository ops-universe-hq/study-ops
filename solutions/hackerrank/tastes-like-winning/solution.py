n,m=map(int,input().split())
P=1000000007
def count(n,m):
    if m<30 and n>=(1<<m): return 0
    limit=pow(2,m,P)
    total=term=1
    for i in range(1,n+1):
        total=total*(limit-i)%P
        if i&1: term=-term*i%P
        else: term=term*(limit-i)%P
    return (total-term)*(limit-1)*pow(limit,P-2,P)%P
print(count(n,m))

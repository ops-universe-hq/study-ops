n=int(input())
a=list(map(int,input().split()))
m=1000000007
p=[1]
for _ in range(n): p.append(2*p[-1]%m)
print(sum(x*(3*p[n-1]-p[i]-p[n-1-i]) for i,x in enumerate(a))%m)

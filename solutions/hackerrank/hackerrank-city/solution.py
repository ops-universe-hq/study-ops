input()
m=1000000007
n,d,s,p=1,0,0,0
for a in map(int,input().split()):
    p=(4*p+(12*n+8)*s+(16*n*n+12*n+1)*a)%m
    s=(4*s+(3*n+2)*d+(8*n+3)*a)%m
    d=(2*d+3*a)%m
    n=(4*n+2)%m
print(p)

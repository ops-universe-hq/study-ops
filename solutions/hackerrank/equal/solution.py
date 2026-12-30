def cost(x):
    return x//5+x%5//2+x%5%2
for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    m=min(a)
    print(min(sum(cost(x-m+k) for x in a) for k in range(5)))

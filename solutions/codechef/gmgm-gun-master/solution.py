for _ in range(int(input())):
    a,b=map(int,input().split())
    m=[False]+[x>b for x in map(int,input().split())]
    print(sum(x!=y for x,y in zip(m,m[1:])))

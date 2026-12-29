for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print(max(4-c,c-2*(a+b),c%2))

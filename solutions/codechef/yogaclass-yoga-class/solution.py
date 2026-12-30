for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print(a//2*max(2*b,c)+a%2*b)

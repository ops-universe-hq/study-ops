for _ in range(int(input())):
    a,b=map(int,input().split())
    print((sum(map(int,input().split()))+b-1)//b)

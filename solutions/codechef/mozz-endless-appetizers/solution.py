for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print((a+c//30+b-1)//b)

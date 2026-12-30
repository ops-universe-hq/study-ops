for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    print(b-a+d-c+2-max(0,min(b,d)-max(a,c)+1))

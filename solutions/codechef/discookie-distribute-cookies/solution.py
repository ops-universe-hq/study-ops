for _ in range(int(input())):
    a,b=map(int,input().split())
    print(a-b if b<a else min(b%a,(-b)%a))

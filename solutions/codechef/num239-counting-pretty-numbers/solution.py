for _ in range(int(input())):
    a,b=map(int,input().split())
    print(sum((b-d)//10-(a-1-d)//10 for d in (2,3,9)))

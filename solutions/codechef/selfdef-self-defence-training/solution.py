for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(sum(10<=x<=60 for x in a))

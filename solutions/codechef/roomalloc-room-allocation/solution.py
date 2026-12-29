for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(sum((x+1)//2 for x in a))

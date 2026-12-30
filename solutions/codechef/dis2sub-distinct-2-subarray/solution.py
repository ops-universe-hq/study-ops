for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(2 if len(set(a))>1 else -1)

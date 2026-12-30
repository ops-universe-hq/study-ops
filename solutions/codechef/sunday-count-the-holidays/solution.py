for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(8+sum(x%7 not in (0,6) for x in set(a)))

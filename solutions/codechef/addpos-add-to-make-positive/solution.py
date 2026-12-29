for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(max(0,-(sum(a)//len(a))))

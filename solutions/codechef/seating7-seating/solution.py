for _ in range(int(input())):
    a,b,c=map(int,input().split())
    s=set(map(int,input().split()))
    print(*[i for i in range(1,a+1) if i not in s][:c])

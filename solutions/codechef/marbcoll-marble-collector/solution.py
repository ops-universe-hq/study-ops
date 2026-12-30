for _ in range(int(input())):
    a,b=map(int,input().split())
    print(b-len(set(map(int,input().split()))))

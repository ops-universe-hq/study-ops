for _ in range(int(input())):
    speeds=[]
    for i in range(int(input())):
        d,t=map(int,input().split())
        speeds.append(d//t)
    print(speeds.index(max(speeds))+1)

for _ in range(int(input())):
    scores=[]
    for i in range(22):
        r,w=map(int,input().split())
        scores.append(r+20*w)
    print(scores.index(max(scores))+1)

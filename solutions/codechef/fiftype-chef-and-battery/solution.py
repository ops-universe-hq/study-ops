d={50:0}
q=[50]
for x in q:
    for y in (x-2,x+3):
        if 0<=y<=100 and y not in d:
            d[y]=d[x]+1
            q.append(y)
for _ in range(int(input())):
    print(d[int(input())])

def journeyToMoon(n, astronaut):
    graph=[[] for _ in range(n)]
    for a,b in astronaut: graph[a].append(b); graph[b].append(a)
    seen=bytearray(n)
    prefix=answer=0
    for start in range(n):
        if seen[start]: continue
        seen[start]=1; stack=[start]; size=0
        while stack:
            u=stack.pop(); size+=1
            for v in graph[u]:
                if not seen[v]: seen[v]=1; stack.append(v)
        answer += prefix*size; prefix += size
    return answer
import os
n,p=map(int,input().split())
ast=[tuple(map(int,input().split())) for _ in range(p)]
with open(os.environ['OUTPUT_PATH'],'w') as f: f.write(str(journeyToMoon(n,ast))+'\n')

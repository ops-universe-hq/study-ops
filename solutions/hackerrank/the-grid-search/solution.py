def gridSearch(G, P):
    height, width = len(P), len(P[0])
    for r in range(len(G) - height + 1):
        start = G[r].find(P[0])
        while start >= 0:
            if all(G[r + i][start:start + width] == P[i] for i in range(height)):
                return 'YES'
            start = G[r].find(P[0], start + 1)
    return 'NO'
import os
t=int(input())
answers=[]
for _ in range(t):
    R,C=map(int,input().split()); G=[input().strip() for _ in range(R)]
    r,c=map(int,input().split()); P=[input().strip() for _ in range(r)]
    answers.append(gridSearch(G,P))
with open(os.environ['OUTPUT_PATH'],'w') as f: f.write('\n'.join(answers)+'\n')

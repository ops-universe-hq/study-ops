class Solution:
    def minMutation(self,startGene,endGene,bank):
        from collections import deque
        q=deque([(startGene,0)])
        remaining=set(bank)
        while q:
            word,d=q.popleft()
            if word==endGene: return d
            for v in list(remaining):
                if sum(x!=y for x,y in zip(word,v))==1:
                    q.append((v,d+1))
                    remaining.remove(v)
        return -1

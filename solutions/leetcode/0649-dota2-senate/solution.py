class Solution:
    def predictPartyVictory(self,senate):
        from collections import deque
        r=deque(i for i,c in enumerate(senate) if c=='R')
        d=deque(i for i,c in enumerate(senate) if c=='D')
        while r and d:
            a,b=r.popleft(),d.popleft()
            if a<b: r.append(a+len(senate))
            else: d.append(b+len(senate))
        return 'Radiant' if r else 'Dire'

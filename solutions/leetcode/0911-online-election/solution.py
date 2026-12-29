class TopVotedCandidate:
    def __init__(self,persons,times):
        from collections import Counter
        self.times=times
        self.leaders=[]
        counts=Counter()
        best=0
        for p in persons:
            counts[p]+=1
            if counts[p]>=best:
                best=counts[p]
                leader=p
            self.leaders.append(leader)
    def q(self,t):
        from bisect import bisect_right
        return self.leaders[bisect_right(self.times,t)-1]

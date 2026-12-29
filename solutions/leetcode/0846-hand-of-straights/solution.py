class Solution:
    def isNStraightHand(self,hand,groupSize):
        from collections import Counter
        c=Counter(hand)
        for x in sorted(c):
            n=c[x]
            if not n: continue
            for i in range(x,x+groupSize):
                if c[i]<n: return False
                c[i]-=n
        return True

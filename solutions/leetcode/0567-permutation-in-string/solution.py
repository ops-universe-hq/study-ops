class Solution:
    def checkInclusion(self,s1,s2):
        from collections import Counter
        n=len(s1)
        c=Counter(s1)
        w=Counter(s2[:n])
        if w==c: return True
        for i in range(n,len(s2)):
            w[s2[i]]+=1
            w[s2[i-n]]-=1
            if w==c: return True
        return False

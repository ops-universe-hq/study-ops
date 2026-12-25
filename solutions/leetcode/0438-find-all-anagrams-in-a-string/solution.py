class Solution:
    def findAnagrams(self,s,p):
        from collections import Counter
        target=Counter(p)
        window=Counter()
        out=[]
        n=len(p)
        for i,c in enumerate(s):
            window[c]+=1
            if i>=n: window[s[i-n]]-=1
            if window==target: out.append(i-n+1)
        return out

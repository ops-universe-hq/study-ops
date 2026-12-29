class Solution:
    def numMatchingSubseq(self,s,words):
        from collections import defaultdict
        waiting=defaultdict(list)
        for word in words:
            it=iter(word)
            waiting[next(it)].append(it)
        count=0
        for c in s:
            for it in waiting.pop(c,[]):
                x=next(it,None)
                if x is None: count+=1
                else: waiting[x].append(it)
        return count

class Solution:
    def leastInterval(self,tasks,n):
        from collections import Counter
        counts=Counter(tasks)
        top=max(counts.values())
        slots=(top-1)*(n+1)+sum(x==top for x in counts.values())
        return max(slots,len(tasks))

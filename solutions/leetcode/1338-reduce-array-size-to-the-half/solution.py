class Solution:
    def minSetSize(self,arr):
        from collections import Counter
        removed=0
        for i,(_,v) in enumerate(Counter(arr).most_common(),1):
            removed+=v
            if removed*2>=len(arr): return i

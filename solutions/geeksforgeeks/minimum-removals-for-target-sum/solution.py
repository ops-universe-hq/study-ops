class Solution:
    def minRemovals(self, arr, k):
        goal = sum(arr)-k
        if goal<0: return -1
        if goal==0: return len(arr)
        left = total = 0
        best = -1
        for i,x in enumerate(arr):
            total += x
            while total>goal:
                total -= arr[left]
                left += 1
            if total==goal:
                best = max(best,i-left+1)
        return len(arr)-best if best>=0 else -1

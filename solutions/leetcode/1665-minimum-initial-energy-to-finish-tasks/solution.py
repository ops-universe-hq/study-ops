class Solution:
    def minimumEffort(self, tasks):
        ans = 0
        for a,b in sorted(tasks,key=lambda p:p[1]-p[0]):
            ans = max(ans+a,b)
        return ans

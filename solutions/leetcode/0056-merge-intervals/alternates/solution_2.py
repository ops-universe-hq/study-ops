class Solution:
    def merge(self, intervals):
        ans = []
        for a,b in sorted(intervals):
            if ans and a <= ans[-1][1]:
                ans[-1][1] = max(ans[-1][1], b)
            else:
                ans.append([a,b])
        return ans

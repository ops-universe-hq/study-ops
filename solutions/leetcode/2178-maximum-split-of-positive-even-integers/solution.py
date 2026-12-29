class Solution:
    def maximumEvenSplit(self, finalSum):
        if finalSum%2:
            return []
        ans = []
        x = 2
        while x<=finalSum:
            ans.append(x)
            finalSum -= x
            x += 2
        ans[-1] += finalSum
        return ans

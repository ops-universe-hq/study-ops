class Solution:
    def minimumSteps(self, s):
        ones = swaps = 0
        for c in s:
            if c=='1':
                ones += 1
            else:
                swaps += ones
        return swaps

class Solution:
    def solve(self, b, arr):
        for x in arr:
            if x == b:
                b *= 2
        return b

class Solution:
    def distinctCount(self, arr):
        return len(set(map(abs,arr)))

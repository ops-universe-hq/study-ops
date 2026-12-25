class Solution:
    def frequencyCount(self, arr):
        n = len(arr)
        freq = [0] * n
        for x in arr:
            if 1 <= x <= n:
                freq[x - 1] += 1
        return freq

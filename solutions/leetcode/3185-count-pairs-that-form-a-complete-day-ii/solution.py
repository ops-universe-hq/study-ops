class Solution:
    def countCompleteDayPairs(self, hours):
        freq = [0]*24
        ans = 0
        for x in hours:
            ans += freq[-x%24]
            freq[x%24] += 1
        return ans

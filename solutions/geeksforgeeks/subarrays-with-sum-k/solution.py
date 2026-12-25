class Solution:
    def cntSubarrays(self, arr, k):
        counts = {0: 1}
        total = answer = 0
        for value in arr:
            total += value
            answer += counts.get(total - k, 0)
            counts[total] = counts.get(total, 0) + 1
        return answer

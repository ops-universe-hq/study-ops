class Solution:
    def countInterestingSubarrays(self, nums, modulo, k):
        freq = {0:1}
        count = result = 0
        for x in nums:
            count = (count+(x%modulo==k))%modulo
            result += freq.get((count-k)%modulo,0)
            freq[count] = freq.get(count,0)+1
        return result

class Solution:
    def minAdjacentSwaps(self, nums, a, b):
        middle = high = swaps = 0
        for x in nums:
            if x < a:
                swaps += middle+high
            elif x <= b:
                swaps += high
                middle += 1
            else:
                high += 1
        return swaps % 1000000007

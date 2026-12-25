class Solution:
    def findSubarray(self, arr):
        frequency = {0: 1}
        prefix = total = 0
        for value in arr:
            prefix += value
            previous = frequency.get(prefix, 0)
            total += previous
            frequency[prefix] = previous + 1
        return total

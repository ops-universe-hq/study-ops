class Solution:
    def longestConsecutive(self, arr):
        values = set(arr)
        longest = 0
        for start in values:
            if start - 1 in values:
                continue
            end = start + 1
            while end in values:
                end += 1
            longest = max(longest, end - start)
        return longest

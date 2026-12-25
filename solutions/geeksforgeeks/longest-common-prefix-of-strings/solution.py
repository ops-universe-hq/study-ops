class Solution:
    def longestCommonPrefix(self, arr):
        if not arr:
            return ""

        # Sort the array to easily compare the first and last strings
        arr.sort()

        first = arr[0]
        last = arr[-1]
        min_len = min(len(first), len(last))

        i = 0
        while i < min_len and first[i] == last[i]:
            i += 1

        return first[:i]

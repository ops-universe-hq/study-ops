class Solution:
    def maxLength(self, arr):
        first_seen = {0: -1}
        prefix = longest = 0
        for index, value in enumerate(arr):
            prefix += value
            if prefix in first_seen:
                longest = max(longest, index - first_seen[prefix])
            else:
                first_seen[prefix] = index
        return longest

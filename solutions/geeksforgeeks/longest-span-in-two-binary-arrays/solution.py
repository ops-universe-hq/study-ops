class Solution:
    def equalSumSpan(self, a1, a2):
        n = len(a1)
        diff_map = {0: -1}
        max_len = 0
        diff = 0

        for i in range(n):
            diff += a1[i] - a2[i]
            if diff in diff_map:
                max_len = max(max_len, i - diff_map[diff])
            else:
                diff_map[diff] = i

        return max_len

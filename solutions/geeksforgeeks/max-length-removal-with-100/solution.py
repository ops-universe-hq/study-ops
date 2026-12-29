class Solution:
    def maxLen(self, s):
        stack = [-1]
        best = 0
        for i, c in enumerate(s):
            stack.append(i)
            if len(stack) >= 4 and c == '0' and s[stack[-2]] == '0' and s[stack[-3]] == '1':
                del stack[-3:]
                best = max(best, i-stack[-1])
        return best

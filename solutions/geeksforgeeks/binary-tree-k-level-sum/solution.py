class Solution:
    def kLevelSum(self, s, k):
        import re
        depth = -1
        total = 0
        for token in re.findall(r'[()]|-?[0-9]+', s):
            if token == '(':
                depth += 1
            elif token == ')':
                depth -= 1
            elif depth == k:
                total += int(token)
        return total

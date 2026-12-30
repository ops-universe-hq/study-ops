class Solution:
    def snakeCase(self, s):
        return '_'.join(s.lower().split())

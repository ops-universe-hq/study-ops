class Solution:
    def maxOdd(self, s):
        return s.rstrip('02468').lstrip('0')

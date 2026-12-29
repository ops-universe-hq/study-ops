class Solution:
    def check_odd_pairs(self, A, B, C):
        return "YES" if len({A%2,B%2,C%2})>1 else "NO"

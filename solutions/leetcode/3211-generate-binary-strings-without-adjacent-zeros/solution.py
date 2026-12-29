class Solution:
    def validStrings(self, n):
        ans = ['']
        for _ in range(n):
            ans = [s+c for s in ans for c in '01' if c=='1' or not s.endswith('0')]
        return ans

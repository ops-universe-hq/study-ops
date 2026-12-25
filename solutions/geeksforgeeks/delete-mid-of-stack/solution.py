class Solution:
    def deleteMid(self, s):
        def solve(s, k):
            if k == 1:
                s.pop()
                return
            temp = s.pop()
            solve(s, k - 1)
            s.append(temp)

        if not s:
            return
        n = len(s)
        mid = n - (n + 1) // 2 + 1
        solve(s, mid)

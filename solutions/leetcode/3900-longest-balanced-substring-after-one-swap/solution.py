class Solution:
    def longestBalanced(self, s):
        from collections import defaultdict, deque
        limit = 2*min(s.count('0'),s.count('1'))
        pos = defaultdict(deque)
        pos[0].append(0)
        balance = ans = 0
        for i,c in enumerate(s,1):
            balance += 1 if c=='1' else -1
            for d in (balance,balance-2,balance+2):
                a = pos[d]
                while a and a[0] < i-limit:
                    a.popleft()
                if a:
                    ans = max(ans,i-a[0])
            pos[balance].append(i)
        return ans

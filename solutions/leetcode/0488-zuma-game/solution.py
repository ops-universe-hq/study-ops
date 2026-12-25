class Solution:
    def findMinStep(self, board, hand):
        import re
        from functools import cache
        @cache
        def dfs(s,h):
            if not s:
                return 0
            if not h or any(s.count(c)+h.count(c)<3 for c in set(s)):
                return 9
            ans = 9
            for c in set(h):
                rest = h.replace(c,'',1)
                for i,x in enumerate(s):
                    if i and s[i-1]==c:
                        continue
                    if x!=c and (not i or s[i-1]!=x):
                        continue
                    a = s[:i]+c+s[i:]
                    while True:
                        b = re.sub(r'(.)\1{2,}','',a)
                        if b==a:
                            break
                        a = b
                    ans = min(ans,1+dfs(a,rest))
            return ans
        res = dfs(board,hand)
        return res if res<=len(hand) else -1

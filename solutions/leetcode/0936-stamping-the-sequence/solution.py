class Solution:
    def movesToStamp(self, stamp, target):
        t = list(target)
        m = len(stamp)
        ans = []
        left = len(t)
        while left:
            before = left
            for i in range(len(t)-m+1):
                if all(t[i+j] in ('?',c) for j,c in enumerate(stamp)):
                    count = m-t[i:i+m].count('?')
                    if count:
                        ans.append(i)
                        left -= count
                        t[i:i+m] = ['?']*m
            if left==before:
                return []
        return ans[::-1]

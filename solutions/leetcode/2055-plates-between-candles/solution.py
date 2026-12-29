class Solution:
    def platesBetweenCandles(self, s, queries):
        from bisect import bisect_left,bisect_right
        pos = [i for i,c in enumerate(s) if c=='|']
        ans = []
        for a,b in queries:
            i = bisect_left(pos,a)
            j = bisect_right(pos,b)-1
            ans.append(pos[j]-pos[i]-(j-i) if i<j else 0)
        return ans

class Solution:
    def intersectionSizeTwo(self, intervals):
        a = b = -1
        ans = 0
        for l,r in sorted(intervals,key=lambda t:(t[1],-t[0])):
            if l>b:
                a,b = r-1,r
                ans += 2
            elif l>a:
                a,b = b,r
                ans += 1
        return ans

class Solution:
    def maxBuilding(self, n, restrictions):
        a = sorted(restrictions+[[1,0]])
        for i in range(1,len(a)):
            x,h = a[i-1]
            a[i][1] = min(a[i][1],h+a[i][0]-x)
        ans = a[-1][1]+n-a[-1][0]
        for i in range(len(a)-2,-1,-1):
            x,h = a[i+1]
            d = x-a[i][0]
            a[i][1] = min(a[i][1],h+d)
            ans = max(ans,(a[i][1]+h+d)//2)
        return ans

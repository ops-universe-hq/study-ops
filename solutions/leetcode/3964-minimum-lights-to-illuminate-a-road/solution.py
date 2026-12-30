class Solution:
    def minLights(self, lights):
        n = len(lights)
        diff = [0]*(n+1)
        for i,v in enumerate(lights):
            if v:
                diff[max(0,i-v)] += 1
                diff[min(n,i+v+1)] -= 1
        cover = ans = 0
        end = -1
        for i in range(n):
            cover += diff[i]
            if not cover and i>end:
                ans += 1
                end = i+2
        return ans

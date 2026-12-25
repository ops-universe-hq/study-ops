class Solution:
    def countRoutes(self, locations, start, finish, fuel):
        from functools import cache
        @cache
        def dp(i,f):
            if abs(locations[i]-locations[finish])>f:
                return 0
            ans = int(i==finish)
            for j,x in enumerate(locations):
                d = abs(x-locations[i])
                if 0<d<=f:
                    ans += dp(j,f-d)
            return ans%1000000007
        return dp(start,fuel)

class Solution:
    def minTravelTime(self,l,n,k,position,time):
        pref = list(accumulate(time,initial=0))
        @cache
        def dp(prev,i,left):
            if i==n-1: return 0 if left==0 else inf
            cost = pref[i+1]-pref[prev+1]
            return min((position[j]-position[i])*cost+dp(i,j,left-(j-i-1))
                       for j in range(i+1,min(n,i+left+2)))
        return dp(-1,0,k)

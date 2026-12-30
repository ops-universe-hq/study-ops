class Solution:
    def shadowPairs(self,nums):
        from sortedcontainers import SortedList
        def solve(l,r):
            if r-l<=1: return 0
            m=(l+r)//2
            ans=solve(l,m)+solve(m,r)
            seen=SortedList([inf])
            left=[]
            for i in range(m-1,l-1,-1):
                x=nums[i]
                left.append((seen[seen.bisect_right(x)],x))
                seen.add(x)
            left.sort()
            seen=SortedList([-inf])
            right=[]
            for i in range(m,r):
                y=nums[i]
                right.append((y,seen[seen.bisect_left(y)-1]))
                seen.add(y)
            active=SortedList()
            for y,b in sorted(right,reverse=True):
                while left and left[-1][0]>=y:
                    active.add(left.pop()[1])
                ans+=active.bisect_left(y)-active.bisect_left(b)
            return ans
        return solve(0,len(nums))

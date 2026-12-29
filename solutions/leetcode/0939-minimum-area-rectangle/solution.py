class Solution:
    def minAreaRect(self,points):
        seen=set()
        ans=float('inf')
        for x,y in points:
            for a,b in seen:
                if a!=x and b!=y and (a,y) in seen and (x,b) in seen:
                    ans=min(ans,abs((x-a)*(y-b)))
            seen.add((x,y))
        return 0 if ans==float('inf') else ans

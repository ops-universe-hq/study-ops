class Solution:
    def numTilePossibilities(self,tiles):
        from collections import Counter
        c=Counter(tiles)
        def visit():
            ans=0
            for x in c:
                if c[x]:
                    c[x]-=1
                    ans+=1+visit()
                    c[x]+=1
            return ans
        return visit()

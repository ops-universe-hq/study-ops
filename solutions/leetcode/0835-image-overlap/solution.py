class Solution:
    def largestOverlap(self,img1,img2):
        from collections import Counter
        def ones(a):
            return [(i,j) for i,r in enumerate(a) for j,x in enumerate(r) if x]
        p,q=ones(img1),ones(img2)
        c=Counter((i-u,j-v) for i,j in p for u,v in q)
        return max(c.values(),default=0)

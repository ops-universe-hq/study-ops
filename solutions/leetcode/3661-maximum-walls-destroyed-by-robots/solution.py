class Solution:
    def maxWalls(self,robots,distance,walls):
        walls.sort()
        pairs=sorted(zip(robots,distance))
        prev=end=-inf
        left=right=0
        def count(l,r):
            return max(0,bisect_right(walls,r)-bisect_left(walls,l))
        for i,(x,d) in enumerate(pairs):
            lo=max(prev+1,x-d)
            hi=min(x+d,pairs[i+1][0]-1) if i+1<len(pairs) else x+d
            left,right=max(left+count(lo,x),right+count(max(lo,end+1),x)),max(left,right)+count(x,hi)
            prev,end=x,hi
        return max(left,right)

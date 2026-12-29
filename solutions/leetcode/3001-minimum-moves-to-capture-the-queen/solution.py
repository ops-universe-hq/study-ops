class Solution:
    def minMovesToCaptureTheQueen(self, a, b, c, d, e, f):
        for x,y,dirs,block in [(a,b,[(1,0),(0,1),(-1,0),(0,-1)],(c,d)),(c,d,[(1,1),(1,-1),(-1,1),(-1,-1)],(a,b))]:
            for dx,dy in dirs:
                i,j = x+dx,y+dy
                while 1<=i<=8 and 1<=j<=8 and (i,j)!=block:
                    if (i,j)==(e,f):
                        return 1
                    i += dx
                    j += dy
        return 2

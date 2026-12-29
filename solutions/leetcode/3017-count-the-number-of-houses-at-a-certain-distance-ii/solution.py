class Solution:
    def countOfPairs(self, n, x, y):
        if x>y:
            x,y = y,x
        ans = [0]*(n+2)
        for i in range(1,n+1):
            left = min(abs(i-x),abs(i-y)+1)
            right = min(abs(i-y),abs(i-x)+1)
            points = sorted({1,x,y,i,n})
            def dist(j):
                return min(abs(i-j),left+abs(j-x),right+abs(j-y))
            for a,b in zip(points,points[1:]):
                u,v = dist(a),dist(b)
                length = b-a
                cut = (length+v-u+1)//2
                cut = min(length,max(0,cut))
                ans[u] += 1
                ans[u+cut] -= 1
                ans[v+1] += 1
                ans[v+length-cut+1] -= 1
            d = dist(n)
            ans[d] += 1
            ans[d+1] -= 1
        from itertools import accumulate
        return list(accumulate(ans))[1:n+1]

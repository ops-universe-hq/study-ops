class Solution:
    def boxDelivering(self, boxes, portsCount, maxBoxes, maxWeight):
        from collections import deque
        n = len(boxes)
        w = [0]*(n+1)
        p = [0]*(n+2)
        for i,(port,weight) in enumerate(boxes,1):
            w[i] = w[i-1]+weight
            p[i] = p[i-1]+int(i>1 and port!=boxes[i-2][0])
        q = deque([(0,0)])
        for i in range(1,n+1):
            while i-q[0][0]>maxBoxes or w[i]-w[q[0][0]]>maxWeight:
                q.popleft()
            ans = q[0][1]+p[i]+2
            v = ans-p[i+1]
            while q and q[-1][1]>=v:
                q.pop()
            q.append((i,v))
        return ans

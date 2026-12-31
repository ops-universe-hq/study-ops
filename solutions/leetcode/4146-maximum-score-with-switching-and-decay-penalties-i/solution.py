class Solution:
    def maxScore(self, events, transitionCost, decay):
        from collections import deque
        lines = [deque() for _ in range(3)]
        sums = [0]*3
        prev = [0]*3
        for j,row in enumerate(events):
            cur = []
            for s in range(3):
                d = decay[s]
                start = max(prev[r]-transitionCost[r][s] for r in range(3) if r!=s) if j else 0
                m = d*j
                b = start-sums[s]-d*j*(j+1)//2
                q = lines[s]
                if not q or m!=q[-1][0] or b>q[-1][1]:
                    if q and m==q[-1][0]:
                        q.pop()
                    while len(q)>1:
                        a,c = q[-2]
                        e,f = q[-1]
                        if (c-f)*(m-e)<(f-b)*(e-a):
                            break
                        q.pop()
                    q.append((m,b))
                x = j+1
                sums[s] += row[s]
                while len(q)>1 and q[0][0]*x+q[0][1]<=q[1][0]*x+q[1][1]:
                    q.popleft()
                cur.append(sums[s]-d*x*j//2+q[0][0]*x+q[0][1])
            prev = cur
        return max(prev)

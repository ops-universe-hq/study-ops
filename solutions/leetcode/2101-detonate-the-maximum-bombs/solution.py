class Solution:
    def maximumDetonation(self, bombs):
        graph = [[j for j,(a,b,_) in enumerate(bombs) if (a-x)**2+(b-y)**2<=r*r] for x,y,r in bombs]
        best = 0
        for i in range(len(graph)):
            seen = {i}
            stack = [i]
            while stack:
                for v in graph[stack.pop()]:
                    if v not in seen:
                        seen.add(v)
                        stack.append(v)
            best = max(best,len(seen))
        return best

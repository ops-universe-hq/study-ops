class Solution:
    def longestPath(self, parent: list[int], s: str) -> int:
        n=len(parent);children=[[] for _ in parent]
        for i in range(1,n):children[parent[i]].append(i)
        order=[0]
        for v in order:order.extend(children[v])
        down=[1]*n;ans=1
        for v in reversed(order):
            a=b=0
            for u in children[v]:
                if s[u]==s[v]:continue
                length=down[u]
                if length>a:a,b=length,a
                elif length>b:b=length
            down[v]=a+1;ans=max(ans,a+b+1)
        return ans

class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n, edges):
        order=sorted(range(len(edges)),key=lambda i:edges[i][2])
        def mst(skip=-1,force=-1):
            p=list(range(n))
            def root(x):
                while p[x]!=x:
                    p[x]=p[p[x]]
                    x=p[x]
                return x
            total=count=0
            for i in ([force] if force>=0 else [])+order:
                if i==skip: continue
                a,b,w=edges[i]
                x,y=root(a),root(b)
                if x!=y:
                    p[x]=y
                    count+=1
                    total+=w
            return total if count==n-1 else float('inf')
        base=mst()
        critical,pseudo=[],[]
        for i in order:
            if mst(skip=i)>base: critical.append(i)
            elif mst(force=i)==base: pseudo.append(i)
        return [critical,pseudo]

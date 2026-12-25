class Solution:
    def countCombinations(self, pieces, positions):
        from itertools import product
        paths = []
        for piece,(x,y) in zip(pieces,positions):
            cur = [[(x,y)]*8]
            for a,b in product(range(-1,2),repeat=2):
                if not (a or b):
                    continue
                if piece=='rook' and a*b or piece=='bishop' and not a*b:
                    continue
                for d in range(1,8):
                    if not (1<=x+a*d<=8 and 1<=y+b*d<=8):
                        break
                    cur.append([(x+a*min(i,d),y+b*min(i,d)) for i in range(8)])
            paths.append(cur)
        def dfs(i,chosen):
            if i==len(paths):
                return 1
            ans = 0
            for p in paths[i]:
                if all(a!=b for q in chosen for a,b in zip(p,q)):
                    ans += dfs(i+1,chosen+[p])
            return ans
        return dfs(0,[])

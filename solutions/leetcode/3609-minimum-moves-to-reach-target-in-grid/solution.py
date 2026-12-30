class Solution:
    def minMoves(self,sx,sy,tx,ty):
        ans=0
        while tx>=sx and ty>=sy:
            if (tx,ty)==(sx,sy): return ans
            if tx==ty:
                if sx==0: tx=0
                elif sy==0: ty=0
                else: return -1
            elif tx>ty:
                if tx>=2*ty:
                    if tx%2: return -1
                    tx//=2
                else: tx-=ty
            else:
                if ty>=2*tx:
                    if ty%2: return -1
                    ty//=2
                else: ty-=tx
            ans+=1
        return -1

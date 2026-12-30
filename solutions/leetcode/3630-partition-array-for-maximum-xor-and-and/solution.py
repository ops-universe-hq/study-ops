class Solution:
    def maximizeXorAndXor(self,nums):
        ans=0
        selected=[]
        def visit(i,x,a):
            nonlocal ans
            if i:
                y=nums[i-1]
                visit(i-1,x,a&y)
                selected.append(y)
                visit(i-1,x^y,a)
                selected.pop()
                return
            basis={}
            for v in selected:
                v &= ~x
                while v:
                    j=v.bit_length()
                    if j not in basis:
                        basis[j]=v
                        break
                    v^=basis[j]
            best=0
            for j in sorted(basis,reverse=True):
                v=best^basis[j]
                if v>best: best=v
            ans=max(ans,(a if a>=0 else 0)+x+2*best)
        visit(len(nums),0,-1)
        return ans

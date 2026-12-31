class Solution:
    def lexicographicallySmallest(self,s,k):
        n=len(s)
        k=k*2 if n&(n-1) else k//2
        if k>=n: return '-1'
        st=[]
        for c in s:
            while k and st and st[-1]>c:
                st.pop()
                k-=1
            st.append(c)
        return ''.join(st[:len(st)-k])

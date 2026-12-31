class Solution:
    def getSmaller(self,arr):
        n=len(arr)
        ans=[-1]*n
        for order in (range(n),reversed(range(n))):
            st=[]
            for i in order:
                while st and arr[st[-1]]>=arr[i]: st.pop()
                if st:
                    j=st[-1]
                    k=ans[i]
                    if k<0 or (abs(j-i),arr[j],j)<(abs(k-i),arr[k],k): ans[i]=j
                st.append(i)
        return ans

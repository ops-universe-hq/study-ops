class Solution:
    def calculateSpan(self,arr):
        st=[]
        ans=[]
        for i,x in enumerate(arr):
            while st and arr[st[-1]]<=x: st.pop()
            ans.append(i-st[-1] if st else i+1)
            st.append(i)
        return ans

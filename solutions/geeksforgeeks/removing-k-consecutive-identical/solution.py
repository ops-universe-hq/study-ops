class Solution:
    def reducedString(self,k,s):
        st=[]
        for c in s:
            if st and st[-1][0]==c: st[-1][1]+=1
            else: st.append([c,1])
            if st[-1][1]==k: st.pop()
        return ''.join(c*n for c,n in st)

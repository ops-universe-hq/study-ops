class Solution:
    def removeConsecutiveSame(self, arr):
        st = []
        for word in arr:
            if st and st[-1]==word:
                st.pop()
            else:
                st.append(word)
        return len(st)

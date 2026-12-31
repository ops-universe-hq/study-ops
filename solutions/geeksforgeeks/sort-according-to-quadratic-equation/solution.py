class Solution:
    def sortArray(self, arr, A, B, C):
        a = [A*x*x+B*x+C for x in arr]
        i,j = 0,len(a)-1
        out = []
        while i<=j:
            if (a[i]>a[j])==(A>=0):
                out.append(a[i])
                i += 1
            else:
                out.append(a[j])
                j -= 1
        return out[::-1] if A>=0 else out

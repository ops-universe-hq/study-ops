class Solution:
    def minDifference(self, n, k):
        best = [1]*(k-1)+[n]
        def search(rem,left,low,path):
            nonlocal best
            if left==1:
                if rem>=low and rem-path[0]<best[-1]-best[0]:
                    best = path+[rem]
                return
            d = low
            while d**left<=rem:
                if rem%d==0:
                    search(rem//d,left-1,d,path+[d])
                d += 1
        search(n,k,1,[])
        return best

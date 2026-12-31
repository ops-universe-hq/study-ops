class Solution:
    def quadraticProbing(self, arr, m):
        a = [-1]*m
        for x in dict.fromkeys(arr):
            for i in range(m):
                j = (x+i*i)%m
                if a[j]==-1:
                    a[j] = x
                    break
        return a

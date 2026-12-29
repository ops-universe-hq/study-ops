class Solution:
    def threeSumMulti(self,arr,target):
        from collections import Counter
        from math import comb
        c=Counter(arr)
        total=0
        for x in c:
            for y in c:
                z=target-x-y
                if not x<=y<=z or z not in c: continue
                if x==z: total+=comb(c[x],3)
                elif x==y: total+=comb(c[x],2)*c[z]
                elif y==z: total+=c[x]*comb(c[y],2)
                else: total+=c[x]*c[y]*c[z]
        return total%1000000007

class FindSumPairs:
    def __init__(self,nums1,nums2):
        from collections import Counter
        self.a=nums1
        self.b=nums2
        self.c=Counter(nums2)
    def add(self,index,val):
        self.c[self.b[index]]-=1
        self.b[index]+=val
        self.c[self.b[index]]+=1
    def count(self,tot):
        return sum(self.c[tot-x] for x in self.a)

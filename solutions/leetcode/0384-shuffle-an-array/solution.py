class Solution:
    def __init__(self,nums):
        self.orig=nums[:]
    def reset(self):
        return self.orig[:]
    def shuffle(self):
        import random
        a=self.orig[:]
        random.shuffle(a)
        return a

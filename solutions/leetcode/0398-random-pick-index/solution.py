class Solution:
    def __init__(self,nums):
        self.pos={}
        for i,x in enumerate(nums): self.pos.setdefault(x,[]).append(i)
    def pick(self,target):
        import random
        return random.choice(self.pos[target])

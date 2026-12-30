class Solution:
    def canTransform(self, source, target):
        return sum(source) == sum(target)
